"""Lab map generator: one deterministic, stdlib-only structural map per lab (read-only on code).

Writes labs/<lab>/map/MAP.md and labs/<lab>/map/map.json. Pipeline and method: audit/LAB_MAP_PIPELINE.md.
Usage (repo root):  python audit/tools/lab_map.py [lab ...]      (no argument = every lab)
                    python audit/tools/lab_map.py --check [lab ...]   exit 1 if a written map is stale
Heuristics (call resolution, purity, readers) are name-based; MAP.md says so in every section that uses one.
"""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from isolation import FOREIGN, LABS, SANCTIONED  # noqa: E402  (one source for the isolation rule)

ALL_LABS = sorted(LABS | {"semantic"})
SKIP_DIRS = {".git", "node_modules", "__pycache__", "research", "graph", "temp", "floorplan", "_comlab_skills",
             "audit_tasks", "tasks", "audits", "wiki", "docs", "ARCHIVE", "archive", "Vault", "map"}  # Vault = Obsidian code copies; map = this tool's own output
DATA_EXT = {".json", ".yaml", ".yml", ".csv"}
IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
TAUD = re.compile(r"T-AUD-\d+")
IO_NAMES = {"open", "print", "input", "exec", "eval", "__import__"}
IO_ATTRS = {"read_text", "read_bytes", "write_text", "write_bytes", "mkdir", "unlink", "glob", "rglob", "exists",
            "is_file", "is_dir", "iterdir", "getenv", "system", "Popen", "connect", "execute", "cursor", "info",
            "debug", "warning", "error", "exception", "critical", "now", "today", "perf_counter", "random", "choice",
            "safe_load", "load", "dump", "start_as_current_span", "set_attribute", "add_event", "environ"}
BRANCH_NODES = (ast.If, ast.For, ast.While, ast.IfExp, ast.Try, ast.BoolOp, ast.Match, ast.comprehension)
CAP = 80  # list cap per section in MAP.md; map.json keeps everything


def skipped(p: Path) -> bool:
    return bool(SKIP_DIRS & set(p.parts)) or any(x.startswith(".venv") or x.endswith("egg-info") for x in p.parts)


def is_test(p: Path) -> bool:
    return "tests" in p.parts or p.name.startswith("test_") or p.name == "conftest.py"


class FileFacts:
    """Everything one parse of one file gives: identifier uses, attribute loads, string keys, imports."""

    def __init__(self, path: Path, rel: str):
        self.rel = rel
        self.src = path.read_text(encoding="utf-8", errors="replace")
        try:
            self.tree: ast.AST | None = ast.parse(self.src)
        except SyntaxError:
            self.tree = None
        self.uses: list[tuple[str, int]] = []   # every identifier occurrence (name, attr, ident-like string, kwarg)
        self.attr_load: Counter[str] = Counter()
        self.attr_store: Counter[str] = Counter()
        self.str_keys: Counter[str] = Counter()   # obj["key"] / .get("key")
        self.kwargs: Counter[str] = Counter()
        self.imports: list[tuple[str, int, list[str], int, bool]] = []  # (module, level, names, line, is_import)
        if self.tree is None:
            return
        for n in ast.walk(self.tree):
            if isinstance(n, ast.Name):
                self.uses.append((n.id, n.lineno))
            elif isinstance(n, ast.Attribute):
                self.uses.append((n.attr, n.lineno))
                (self.attr_store if isinstance(n.ctx, ast.Store) else self.attr_load)[n.attr] += 1
            elif isinstance(n, ast.Constant) and isinstance(n.value, str) and IDENT.fullmatch(n.value):
                self.uses.append((n.value, n.lineno))
            elif isinstance(n, ast.keyword) and n.arg:
                self.uses.append((n.arg, getattr(n, "lineno", 0)))
                self.kwargs[n.arg] += 1
            elif isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
                self.str_keys[n.slice.value] += 1
            elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in {"get", "pop"}
                  and n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
                self.str_keys[n.args[0].value] += 1
            if isinstance(n, ast.Import):
                for a in n.names:
                    self.imports.append((a.name, 0, [a.asname or a.name.split(".")[0]], n.lineno, True))
            elif isinstance(n, ast.ImportFrom):
                self.imports.append((n.module or "", n.level, [a.name for a in n.names], n.lineno, False))


def repo_files(root: Path) -> dict[str, FileFacts]:
    out = {}
    for p in sorted(root.rglob("*.py")):
        r = p.relative_to(root)
        if not skipped(r):
            out[r.as_posix()] = FileFacts(p, r.as_posix())
    return out


def lab_tops(lab_dir: Path) -> list[str]:
    return sorted(d.name for d in lab_dir.iterdir() if d.is_dir() and (d / "__init__.py").exists() and d.name != "tests")


def module_name(rel_in_lab: Path) -> str:
    parts = list(rel_in_lab.with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def resolve_from(cur_mod: str, is_pkg: bool, module: str, level: int) -> str:
    if level == 0:
        return module
    base = cur_mod.split(".") if is_pkg else cur_mod.split(".")[:-1]
    base = base[: len(base) - (level - 1)] if level > 1 else base
    return ".".join([*base, module] if module else base)


def branches(fn: ast.AST) -> int:
    return sum(isinstance(n, BRANCH_NODES) for n in ast.walk(fn))


def io_reasons(fn: ast.AST) -> list[str]:
    why = set()
    for n in ast.walk(fn):
        if isinstance(n, (ast.Global, ast.Nonlocal)):
            why.add("global")
        elif isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Name) and f.id in IO_NAMES:
                why.add(f.id)
            elif isinstance(f, ast.Attribute) and f.attr in IO_ATTRS:
                why.add("." + f.attr)
        elif isinstance(n, ast.Attribute) and n.attr == "environ":
            why.add(".environ")
    return sorted(why)


def map_lab(root: Path, lab: str, files: dict[str, FileFacts]) -> dict:
    lab_dir = root / "labs" / lab
    prefix = f"labs/{lab}/"
    tops = lab_tops(lab_dir)
    own = {r: f for r, f in files.items() if r.startswith(prefix)}
    code = {r: f for r, f in own.items() if not is_test(Path(r))}
    tests = {r: f for r, f in own.items() if is_test(Path(r))}

    def kind(rel: str) -> str:
        p = Path(rel).relative_to(prefix)
        return "offline" if (len(p.parts) == 1 or "tools" in p.parts) else "runtime"

    # --- modules, defs, tables -------------------------------------------------------------------------------
    mods, defs, tables, mod_of_rel = {}, {}, [], {}
    for rel, f in sorted(code.items()):
        inlab = Path(rel).relative_to(prefix)
        mod = module_name(inlab)
        mod_of_rel[rel] = mod
        lines = f.src.splitlines()
        mods[mod] = {"file": rel, "kind": kind(rel), "loc": len(lines), "parse_error": f.tree is None,
                     "taud_markers": len(set(TAUD.findall(f.src))), "defs": []}
        if f.tree is None:
            continue
        for node in f.tree.body:  # type: ignore[attr-defined]
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                val = node.value
                tgt = node.targets[0] if isinstance(node, ast.Assign) else node.target
                if isinstance(tgt, ast.Name) and val is not None:
                    size = None
                    if isinstance(val, (ast.Dict,)):
                        size = len(val.keys)
                    elif isinstance(val, (ast.List, ast.Set, ast.Tuple)):
                        size = len(val.elts)
                    elif isinstance(val, ast.Call) and isinstance(val.func, ast.Name) and val.func.id in {
                            "frozenset", "MappingProxyType", "dict", "set"} and val.args and isinstance(
                            val.args[0], (ast.Dict, ast.List, ast.Set, ast.Tuple)):
                        a0 = val.args[0]
                        size = len(a0.keys) if isinstance(a0, ast.Dict) else len(a0.elts)  # type: ignore[union-attr]
                    if size is not None and size >= 3:
                        tables.append({"module": mod, "name": tgt.id, "line": node.lineno, "entries": size})
            items = []
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                items.append((node.name, node, None))
            elif isinstance(node, ast.ClassDef):
                items.append((node.name, node, None))
                for sub in node.body:
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        items.append((f"{node.name}.{sub.name}", sub, node.name))
            for qn, nd, cls in items:
                end = getattr(nd, "end_lineno", nd.lineno)
                key = f"{mod}:{qn}"
                d = {"key": key, "module": mod, "name": qn, "short": qn.split(".")[-1], "line": nd.lineno,
                     "end": end, "loc": end - nd.lineno + 1, "kind": "class" if isinstance(nd, ast.ClassDef) else
                     ("method" if cls else "function"), "cls": cls,
                     "decorated": bool(getattr(nd, "decorator_list", [])),
                     "taud": sorted(set(TAUD.findall("\n".join(lines[nd.lineno - 1:end]))))}
                if not isinstance(nd, ast.ClassDef):
                    d["branches"] = branches(nd)
                    d["io"] = io_reasons(nd)
                else:
                    d["bases"] = [ast.unparse(b) for b in nd.bases]
                    d["fields"] = [s.target.id for s in nd.body
                                   if isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name)]
                d["_node"] = nd
                defs[key] = d
                mods[mod]["defs"].append(key)

    # --- import bindings and call graph (name-based) ----------------------------------------------------------
    mod_edges, outbound, isolation = set(), Counter(), []
    calls: dict[str, set[str]] = defaultdict(set)
    for rel, f in code.items():
        mod = mod_of_rel[rel]
        is_pkg = rel.endswith("__init__.py")
        local = {d["name"]: k for k, d in defs.items() if d["module"] == mod and "." not in d["name"]}
        bind_mod, bind_sym = {}, {}
        for module, level, names, line, plain in f.imports:
            target = resolve_from(mod, is_pkg, module, level)
            top = target.split(".")[0]
            if target in mods or top in tops:
                for nm in names:
                    if plain:
                        bind_mod[nm] = target if nm != target.split(".")[0] else target.split(".")[0]
                    elif f"{target}.{nm}" in mods:
                        bind_mod[nm] = f"{target}.{nm}"
                    else:
                        bind_sym[nm] = f"{target}:{nm}"
                if target in mods:
                    mod_edges.add((mod, target))
                elif any(m.startswith(target + ".") for m in mods) or target.split(".")[0] in tops:
                    for nm in names:
                        if f"{target}.{nm}" in mods:
                            mod_edges.add((mod, f"{target}.{nm}"))
            else:
                if top in FOREIGN and top != lab and (lab, top) not in SANCTIONED:
                    isolation.append(f"{rel}:{line} -> {target}")
                if level == 0:
                    outbound[top] += 1
        for k, d in defs.items():
            if d["module"] != mod or d["kind"] == "class":
                continue
            for n in ast.walk(d["_node"]):
                if not isinstance(n, ast.Call):
                    continue
                fn, tgt = n.func, None
                if isinstance(fn, ast.Name):
                    tgt = local.get(fn.id) or bind_sym.get(fn.id)
                elif isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name):
                    v = fn.value.id
                    if v in {"self", "cls"} and d["cls"]:
                        tgt = f"{mod}:{d['cls']}.{fn.attr}"
                    elif v in bind_mod:
                        tgt = f"{bind_mod[v]}:{fn.attr}"
                    elif v in local or v in bind_sym:
                        tgt = f"{(local.get(v) or bind_sym[v])}.{fn.attr}"
                if tgt and tgt in defs and tgt != k:
                    calls[k].add(tgt)
    for rel, f in sorted(tests.items()):  # the isolation rule covers lab tests too (as isolation.py does)
        for module, level, _names, line, _plain in f.imports:
            top = module.split(".")[0]
            if level == 0 and top in FOREIGN and top != lab and (lab, top) not in SANCTIONED:
                isolation.append(f"{rel}:{line} -> {module}")
    for k, d in defs.items():
        if d["kind"] == "class":
            continue
        d["callees"] = sorted(calls.get(k, ()))
    callers: dict[str, list[str]] = defaultdict(list)
    for k, cs in calls.items():
        for c in cs:
            callers[c].append(k)

    # purity: own I/O, or a resolved in-lab callee that is impure (fixed point)
    impure = {k for k, d in defs.items() if d.get("io")}
    changed = True
    while changed:
        changed = False
        for k, d in defs.items():
            if k not in impure and any(c in impure for c in d.get("callees", [])):
                impure.add(k)
                changed = True
    for k, d in defs.items():
        if d["kind"] != "class":
            d["pure"] = k not in impure

    # --- references: dead-code sieve and public surface -------------------------------------------------------
    data_files = sorted(p for p in lab_dir.rglob("*") if p.is_file() and (
        p.suffix in DATA_EXT or (lab == "semantic" and p.suffix == ".md" and "vocabul" in p.parts))
        and not skipped(p.relative_to(root)) and not is_test(p.relative_to(root)))
    data_tokens: Counter[str] = Counter()
    for p in data_files:
        if p.stat().st_size < 5_000_000:
            data_tokens.update(IDENT.findall(p.read_text(encoding="utf-8", errors="replace")))
    run_uses: Counter[str] = Counter()
    test_uses: Counter[str] = Counter()
    for rel, f in files.items():
        (test_uses if is_test(Path(rel)) else run_uses).update(n for n, _ in f.uses)
    for k, d in defs.items():
        f = files[mods[d["module"]]["file"]]
        inside = sum(1 for n, ln in f.uses if n == d["short"] and d["line"] <= ln <= d["end"])
        d["refs_runtime"] = run_uses[d["short"]] - inside + data_tokens[d["short"]]
        d["refs_tests"] = test_uses[d["short"]]
    dead, test_only = [], []
    for k, d in sorted(defs.items()):
        if d["short"].startswith("__") or d["decorated"] or re.fullmatch(r"do_[A-Z]+|log_message", d["short"]):
            # http.server dispatches do_GET / do_POST / log_message by name
            continue
        if d["refs_runtime"] == 0:
            (test_only if d["refs_tests"] else dead).append(k)

    surface: dict[str, set[str]] = defaultdict(set)
    for rel, f in files.items():
        if rel.startswith(prefix):
            continue
        for module, level, names, _, plain in f.imports:
            if plain:
                names = [module]
            if level == 0 and module.split(".")[0] in tops:
                for nm in names:
                    surface[module if plain else f"{module}:{nm}"].add(rel)
    def exists(key: str) -> bool:  # does an imported module:name still resolve inside the lab?
        module, _, nm = key.partition(":")
        if ".tests" in f".{module}." or module.split(".")[-1].startswith("test"):
            return True  # a lab test fixture module: tests are not mapped, so do not call it missing
        if not nm:
            return module in mods or any(x.startswith(module + ".") for x in mods)
        if f"{module}.{nm}" in mods or f"{module}:{nm}" in defs:
            return True
        return module in mods and bool(re.search(rf"\b{re.escape(nm)}\b", files[mods[module]["file"]].src))
    public = {k: {"importers": sorted(v), "missing": not exists(k)} for k, v in sorted(surface.items())}

    # --- boundary schemas: classes with annotated fields; field readers repo-wide -----------------------------
    schemas = []
    for k, d in sorted(defs.items()):
        if d["kind"] != "class" or not d["fields"]:
            continue
        rows = []
        for fld in d["fields"]:
            if fld == "model_config":  # Pydantic configuration, not a data field
                continue
            reads = sum(f.attr_load[fld] + f.str_keys[fld] for f in files.values() if not is_test(Path(f.rel)))
            writes = sum(f.kwargs[fld] + f.attr_store[fld] for f in files.values() if not is_test(Path(f.rel)))
            rows.append({"field": fld, "reads": reads, "writes": writes, "data_refs": data_tokens[fld],
                         "orphan": reads == 0 and data_tokens[fld] == 0})
        schemas.append({"class": k, "bases": d["bases"], "fields": rows})

    # --- data / rule atoms ------------------------------------------------------------------------------------
    atoms, rules = [], []
    for p in data_files:
        rel = p.relative_to(root).as_posix()
        loaders = sorted((r for r, f in files.items() if p.name in f.src and not is_test(Path(r))),
                         key=lambda r: (not r.startswith(("labs/", "apps/")), r))  # runtime readers first
        a = {"file": rel, "bytes": p.stat().st_size, "loaders": loaders}
        if p.suffix == ".json" and p.stat().st_size < 5_000_000:
            try:
                js = json.loads(p.read_text(encoding="utf-8"))
            except ValueError:
                js = None
            if isinstance(js, dict) and isinstance(js.get("rules"), list):
                a["rules"] = len(js["rules"])
                for r in js["rules"]:
                    if isinstance(r, dict):
                        ev = Counter()
                        for kk in ("chemistry_evidence", "obd_evidence", "dtc_evidence"):
                            for e in r.get(kk) or []:
                                ev[f"{kk.split('_')[0]}:{(e or {}).get('tier', '?')}"] += 1
                        rules.append({"rule_id": r.get("rule_id"), "file": p.name,
                                      "group": r.get("competition_group"), "weight": r.get("base_weight"),
                                      "evidence": dict(sorted(ev.items())), "precondition": r.get("precondition")})
            elif isinstance(js, (dict, list)):
                a["top_entries"] = len(js)
        atoms.append(a)

    # --- doc drift: backticked code-like names that exist nowhere in code or data -----------------------------
    known = set(run_uses) | set(test_uses) | set(data_tokens) | {d["short"] for d in defs.values()}
    for f in files.values():
        if f.tree is not None:
            known.update(n.name for n in ast.walk(f.tree)
                         if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)))
            known.update(a.arg for n in ast.walk(f.tree) if isinstance(n, ast.arguments)
                         for a in [*n.args, *n.kwonlyargs])
    drift, docs_read = [], []
    doc_paths = [lab_dir / "README.md"] + sorted((lab_dir / "docs").rglob("*.md")) if (lab_dir / "docs").exists() \
        else [lab_dir / "README.md"]
    for dp in doc_paths:
        if not dp.exists() or {"ARCHIVE", "archive"} & set(dp.parts):
            continue
        docs_read.append(dp.relative_to(root).as_posix())
        for i, line in enumerate(dp.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for tok in re.findall(r"`([^`\n]+)`", line):
                tok = tok.strip().removesuffix("()")
                if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]*", tok) or re.search(r"\.(py|md|json|ya?ml|csv)$", tok):
                    continue
                last = tok.split(".")[-1]
                codey = ("_" in last and last.lower() == last and len(last) >= 5) or re.fullmatch(
                    r"[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]+)+", last)
                if codey and last not in known and not last.startswith("test_"):
                    drift.append({"doc": dp.relative_to(root).as_posix(), "line": i, "name": tok})

    # --- cross-lab contract rows (DEP-n in docs/CROSS_LAB_DEPENDENCIES.md): live readers per named field -----
    deps = []
    dep_doc = lab_dir / "docs" / "CROSS_LAB_DEPENDENCIES.md"
    if dep_doc.exists():
        for i, line in enumerate(dep_doc.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            mm = re.match(r"\|\s*\*\*(DEP-\d+)\*\*", line)
            if not mm:
                continue
            names = []
            for tok in re.findall(r"`([^`\n]+)`", line):
                tok = tok.strip()
                if re.fullmatch(r"[a-z][a-z0-9_]*_[a-z0-9_]+", tok) and tok not in names:
                    names.append(tok)
            deps.append({"dep": mm.group(1), "line": i, "fields": [
                {"name": n, "reads": sum(f.attr_load[n] + f.str_keys[n] for f in files.values()
                                         if not is_test(Path(f.rel))), "known": n in known} for n in names]})

    for d in defs.values():
        d.pop("_node", None)
    return {"lab": lab, "packages": tops, "modules": mods, "defs": defs, "tables": tables,
            "module_edges": sorted(mod_edges), "outbound_imports": dict(sorted(outbound.items())),
            "isolation_violations": isolation, "public_surface": public, "schemas": schemas,
            "data_atoms": atoms, "rules": rules, "dead": dead, "test_only": test_only,
            "doc_drift": drift, "docs_read": docs_read, "dep_rows": deps, "callers": {k: sorted(v) for k, v in sorted(callers.items())},
            "test_files": len(tests)}


# --- rendering ------------------------------------------------------------------------------------------------
def capped(rows: list[str], total: int | None = None) -> list[str]:
    total = len(rows) if total is None else total
    return rows[:CAP] + ([f"| … {total - CAP} more in `map.json` | | | | |"] if total > CAP else [])


def render(m: dict, sha: str) -> str:
    lab, defs, mods = m["lab"], m["defs"], m["modules"]
    fns = [d for d in defs.values() if d["kind"] != "class"]
    run_fns = [d for d in fns if mods[d["module"]]["kind"] == "runtime"]
    pure = [d for d in run_fns if d["pure"]]
    L = [f"# {lab} — structural map", "",
         f"GENERATED by `audit/tools/lab_map.py` at app commit `{sha}`. Do not edit by hand: regenerate with",
         f"`python audit/tools/lab_map.py {lab}`. Method, axes and limits: `audit/LAB_MAP_PIPELINE.md`.", "",
         "## 1. Summary", "",
         "| measure | value |", "|---|---|",
         f"| packages | {', '.join(m['packages']) or 'none (data-only lab)'} |",
         f"| modules runtime / offline | {sum(v['kind'] == 'runtime' for v in mods.values())} / "
         f"{sum(v['kind'] == 'offline' for v in mods.values())} |",
         f"| LOC runtime / offline | {sum(v['loc'] for v in mods.values() if v['kind'] == 'runtime')} / "
         f"{sum(v['loc'] for v in mods.values() if v['kind'] == 'offline')} |",
         f"| functions+methods (runtime) / pure | {len(run_fns)} / {len(pure)} |",
         f"| classes / with annotated fields | {sum(d['kind'] == 'class' for d in defs.values())} / {len(m['schemas'])} |",
         f"| module-level tables (>=3 entries) | {len(m['tables'])} |",
         f"| data atoms / rules | {len(m['data_atoms'])} / {len(m['rules'])} |",
         f"| public surface (names imported from outside) | {len(m['public_surface'])} |",
         f"| isolation violations (code and tests) | {len(m['isolation_violations'])} |",
         f"| stale outside importers (name missing in lab) | {sum(v['missing'] for v in m['public_surface'].values())} |",
         f"| dead candidates / test-only | {len(m['dead'])} / {len(m['test_only'])} |",
         f"| orphan schema fields | {sum(r['orphan'] for s in m['schemas'] for r in s['fields'])} |",
         f"| doc names absent from code | {len(m['doc_drift'])} |",
         f"| distinct T-AUD markers in code | {len({t for d in defs.values() for t in d['taud']})} |",
         f"| test files | {m['test_files']} |",
         "| branch coverage | ABSENT (coverage.py not in the venv; pipeline step 9) |", ""]

    L += ["## 2. Modules", "", "| module | kind | LOC | defs | T-AUD markers |", "|---|---|---|---|---|"]
    L += [f"| `{k}` | {v['kind']} | {v['loc']} | {len(v['defs'])} | {v['taud_markers']} |"
          + (" PARSE ERROR |" if v["parse_error"] else "") for k, v in sorted(mods.items())]
    rt_edges = [(a, b) for a, b in m["module_edges"] if mods.get(a, {}).get("kind") == "runtime"]
    if rt_edges:
        ids = {n: f"m{i}" for i, n in enumerate(sorted({x for e in rt_edges for x in e}))}
        L += ["", "Runtime module imports (in-lab):", "", "```mermaid", "flowchart LR"]
        L += [f'  {i}["{n}"]' for n, i in ids.items()] + [f"  {ids[a]} --> {ids[b]}" for a, b in rt_edges] + ["```"]

    L += ["", "## 3. Public surface — who outside the lab imports what", "",
          "`missing in lab` = the importer names a module or symbol the lab no longer has (a stale importer).", "",
          "| imported name | importing files (non-lab) |", "|---|---|"]
    L += capped([f"| `{k}`{' **missing in lab**' if v['missing'] else ''} | {len(v['importers'])}: "
                 f"{', '.join(f'`{x}`' for x in v['importers'][:4])}{' …' if len(v['importers']) > 4 else ''} |"
                 for k, v in m["public_surface"].items()])
    L += ["", "## 4. Isolation", "",
          f"Outbound top-level imports (runtime and offline): "
          f"{', '.join(f'`{k}` {v}' for k, v in m['outbound_imports'].items()) or 'none'}.", "",
          "Forbidden cross-lab imports (rule in `audit/tools/isolation.py`): "
          + ("none." if not m["isolation_violations"] else "")]
    L += [f"- `{v}`" for v in m["isolation_violations"]]

    L += ["", "## 5. Axis A — boundary schema atoms", "",
          "Classes with annotated fields. reads = attribute loads + string-key reads in non-test code repo-wide;",
          "writes = keyword args + attribute stores. Name-based: a field name shared with another class inflates",
          "its counts, so a non-zero count is not proof of a live reader. `orphan` = no read and no data token.", ""]
    for s in m["schemas"]:
        L += [f"### `{s['class']}` ({', '.join(s['bases']) or 'no base'})", "",
              "| field | reads | writes | data refs | orphan |", "|---|---|---|---|---|"]
        L += [f"| `{r['field']}` | {r['reads']} | {r['writes']} | {r['data_refs']} | {'**yes**' if r['orphan'] else ''} |"
              for r in s["fields"]] + [""]

    if m["dep_rows"]:
        L += ["### Cross-lab contract rows (`docs/CROSS_LAB_DEPENDENCIES.md`)", "",
              "Each backticked snake_case name in a DEP row, with its non-test reads repo-wide. `absent` = the name",
              "occurs nowhere in code or data (a retired or never-built contract item).", "",
              "| DEP | doc line | fields (reads) |", "|---|---|---|"]
        L += [f"| {r['dep']} | {r['line']} | " + (", ".join(
            f"`{x['name']}` {x['reads']}{' **absent**' if not x['known'] else ''}" for x in r["fields"]) or "—") + " |"
              for r in m["dep_rows"]] + [""]

    L += ["## 6. Axis B — decision tables and decision-heavy functions", "",
          "| module-level table | entries | line |", "|---|---|---|"]
    L += capped([f"| `{t['module']}:{t['name']}` | {t['entries']} | {t['line']} |"
                 for t in sorted(m["tables"], key=lambda t: (-t["entries"], t["module"], t["name"]))])
    heavy = sorted((d for d in run_fns if d["branches"] >= 6), key=lambda d: (-d["branches"], d["key"]))
    L += ["", "Runtime functions with 6 or more branch nodes (if, loop, try, bool-op, match, comprehension):", "",
          "| function | branches | LOC | pure | T-AUD markers |", "|---|---|---|---|---|"]
    L += capped([f"| `{d['key']}` | {d['branches']} | {d['loc']} | {'yes' if d['pure'] else 'no'} | "
                 f"{len(d['taud'])} |" for d in heavy])

    L += ["", "## 7. Axis C — pure kernels and the I/O shell", "",
          "Pure = no I/O call in the body (open, print, Path read/write, env, logging, clock, random, yaml/json",
          "load, tracer spans, `global`) and no resolved in-lab callee that is impure. Name-based: a call through",
          "an unresolved object is not followed.", "",
          "| impure runtime function | own I/O reasons |", "|---|---|"]
    L += capped([f"| `{d['key']}` | {', '.join(d['io']) or '(through a callee)'} |"
                 for d in sorted(run_fns, key=lambda d: d["key"]) if not d["pure"]])
    L += ["", f"Pure runtime functions: {len(pure)} (full list in `map.json`, key `defs`, field `pure`)."]

    L += ["", "## 8. Axis D — data and rule atoms", "",
          "| data file | bytes | entries | loaded by (file names it) |", "|---|---|---|---|"]
    L += capped([f"| `{a['file']}` | {a['bytes']} | {a.get('rules', a.get('top_entries', ''))} | "
                 f"{', '.join(f'`{x}`' for x in a['loaders'][:3]) or '**none**'}{' …' if len(a['loaders']) > 3 else ''} |"
                 for a in m["data_atoms"]])
    if m["rules"]:
        L += ["", "| rule | file | group | weight | evidence (kind:tier count) | precondition |",
              "|---|---|---|---|---|---|"]
        L += [f"| {r['rule_id']} | {r['file']} | {r['group']} | {r['weight']} | "
              f"{', '.join(f'{k} {v}' for k, v in r['evidence'].items())} | {r['precondition'] or ''} |"
              for r in m["rules"]]

    L += ["", "## 9. Call graph (runtime, in-lab, name-based)", "",
          "| function | callees | callers |", "|---|---|---|"]
    graph_rows = [f"| `{d['key']}` | {', '.join(f'`{c.split(':')[1]}`' for c in d['callees']) or '—'} | "
                  f"{len(m['callers'].get(d['key'], []))} |"
                  for d in sorted(run_fns, key=lambda d: d["key"]) if d["callees"] or m["callers"].get(d["key"])]
    L += capped(graph_rows)

    L += ["", "## 10. Dead-code sieve", "",
          "A runtime-or-offline def whose name occurs nowhere else in non-test Python (names, attributes,",
          "identifier strings, kwargs) and in no lab data file. Decorated and dunder defs are skipped. A",
          "candidate is a lead for a probe, not a deletion order (dynamic dispatch by built strings is not seen).", "",
          f"Dead candidates ({len(m['dead'])}): " + (", ".join(f"`{k}`" for k in m["dead"][:CAP]) or "none.")
          + (" …" if len(m["dead"]) > CAP else ""), "",
          f"Referenced by tests only ({len(m['test_only'])}): "
          + (", ".join(f"`{k}`" for k in m["test_only"][:CAP]) or "none.") + (" …" if len(m["test_only"]) > CAP else "")]

    marked = sorted((d for d in defs.values() if d["taud"]), key=lambda d: (-len(d["taud"]), d["key"]))
    L += ["", "## 11. Edge-case markers (T-AUD ids in a def's lines)", "",
          "Input for `simplifying-lab-by-root-cause`: many patch ids in one def point at one shared cause.", "",
          "| def | markers | ids |", "|---|---|---|"]
    L += capped([f"| `{d['key']}` | {len(d['taud'])} | {' '.join(d['taud'][:6])}{' …' if len(d['taud']) > 6 else ''} |"
                 for d in marked])

    L += ["", "## 12. Doc drift — backticked code names absent from code and data", "",
          f"Docs read: {', '.join(f'`{x}`' for x in m['docs_read']) or 'none'}.", "",
          "| doc:line | name |", "|---|---|"]
    L += capped([f"| `{x['doc']}:{x['line']}` | `{x['name']}` |" for x in m["doc_drift"]])
    L += ["", "## 13. Not measured here", "",
          "- Branch coverage (ABSENT): needs coverage.py in a throwaway venv (pipeline step 9).",
          "- Type-resolved field readers (ABSENT): name-based counts stand in for pyright (pipeline section 2).",
          "- Mutation testing of rule operators (ABSENT): out of scope of the map.", ""]
    return "\n".join(L)


def main(argv: list[str]) -> int:
    check = "--check" in argv
    labs = [a for a in argv if not a.startswith("--")] or ALL_LABS
    root = Path.cwd()
    if not (root / "labs").is_dir():
        print("run from the repo root", file=sys.stderr)
        return 2
    sha = subprocess.run(["git", "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True).stdout.strip()
    files = repo_files(root)
    stale = 0
    for lab in labs:
        m = map_lab(root, lab, files)
        out = root / "labs" / lab / "map"
        md = render(m, sha)
        js = json.dumps(m, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
        if check:
            cur = (out / "map.json").read_text(encoding="utf-8") if (out / "map.json").exists() else ""
            if cur != js:
                stale += 1
                print(f"STALE: labs/{lab}/map")
            continue
        out.mkdir(exist_ok=True)
        (out / "MAP.md").write_text(md, encoding="utf-8", newline="\n")
        (out / "map.json").write_text(js, encoding="utf-8", newline="\n")
        print(f"{lab}: modules {len(m['modules'])} defs {len(m['defs'])} dead {len(m['dead'])} "
              f"orphans {sum(r['orphan'] for s in m['schemas'] for r in s['fields'])} drift {len(m['doc_drift'])} "
              f"isolation {len(m['isolation_violations'])}")
    return 1 if stale else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
