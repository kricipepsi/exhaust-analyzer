"""Checker for the logic-audit area files (T-AUD-671..678, 774..780).

Usage (from C:/4DApp/repo):
    python -X utf8 audit/logic_20261213/check_area.py T-AUD-671 [--md <path>] [--no-probes] [--list]

--list prints the row's in-scope files, one per line, and exits 0.

Reads audit/logic_20261213/areas/<ID>.md (or --md) and checks:
  1. `## Modules read` names every in-scope file of the row (the scope is fixed here, by Cowork).
  2. `## Defects` rows `| D<n> | <class 1-7> | <file:line> | <HIGH|MEDIUM|LOW> | <repro> | <summary> |`:
     the file exists and has that line; repro is UNREPRODUCED or the probe
     audit/logic_20261213/probes/<ID>/D<n>.py, which exists.
  3. Each probe runs (120 s cap) with exit 0 and prints a line starting `REPRO D<n>`.
Prints one ERROR line per failure and exits 1; else prints the OK line and exits 0.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the repo root
EXCL_PARTS = {"tests", "__pycache__", "archive", "docs", "wiki", "graph"}

# Row -> (include specs, excluded files or dirs). A spec is a file, or a dir with an extension.
SCOPE: dict[str, tuple[list[tuple[str, str]], list[str]]] = {
    "T-AUD-671": ([("labs/comlab/comlab/core", ".py"), ("labs/comlab/comlab/__init__.py", "")], []),
    "T-AUD-774": ([("labs/comlab/comlab/analytics", ".py"), ("labs/comlab/comlab/observability", ".py")], []),
    "T-AUD-672": ([("labs/comlab/registry/integration_shim.py", ""), ("labs/comlab/registry/shim", ".py"),
                   ("labs/comlab/registry/__init__.py", "")], []),
    "T-AUD-775": ([("labs/comlab/registry/schema_v2.py", "")]
                  + [(f"labs/comlab/registry/rules/{n}.json", "") for n in (
                      "cam_timing", "catalyst_failure", "charging_system", "ecu_fault", "exhaust_leak",
                      "ignition_fault", "invalid_input", "lean_condition")], []),
    "T-AUD-776": ([(f"labs/comlab/registry/rules/{n}.json", "") for n in (
                      "mechanical_wear", "misfire", "no_fault", "non_starter", "overheating", "rich_mixture",
                      "sensor_fault", "vacuum_leak")], []),
    "T-AUD-777": ([("labs/comlab/registry/tools", ".py")], []),
    "T-AUD-673": ([("labs/gaslab/gaslab", ".py")],
                  ["labs/gaslab/gaslab/contracts.py", "labs/gaslab/gaslab/dna_view.py"]),
    "T-AUD-674": ([("labs/obdlab/obdlab", ".py")], ["labs/obdlab/obdlab/schemas"]),
    "T-AUD-675": ([("labs/dtclab/dtclab", ".py")], ["labs/dtclab/dtclab/schemas"]),
    "T-AUD-676": ([("apps/wired/wired", ".py")], []),
    "T-AUD-778": ([("labs/comlab/comlab/schemas", ".py")], []),
    "T-AUD-779": ([("labs/gaslab/gaslab/contracts.py", ""), ("labs/gaslab/gaslab/dna_view.py", ""),
                   ("labs/obdlab/obdlab/schemas", ".py"), ("labs/dtclab/dtclab/schemas", ".py"),
                   ("labs/vinlab/vinlab/models.py", ""), ("labs/dnalab/dnalab/models.py", ""),
                   ("labs/symptomlab/symptomlab/models.py", "")], []),
    "T-AUD-677": ([("apps/ui/ui_payload.py", "")], []),
    "T-AUD-780": ([("apps/ui/app.py", "")], []),
    "T-AUD-678": ([("labs/vinlab/vinlab", ".py"), ("labs/dnalab/dnalab", ".py"), ("labs/symptomlab/symptomlab", ".py")],
                  ["labs/vinlab/vinlab/models.py", "labs/dnalab/dnalab/models.py",
                   "labs/symptomlab/symptomlab/models.py"]),
}

DEFECT_RE = re.compile(r"^\|\s*(D\d+)\s*\|")
SEVERITIES = {"HIGH", "MEDIUM", "LOW"}


def scope_files(row: str) -> list[str]:
    specs, excl = SCOPE[row]
    out: set[str] = set()
    for spec, ext in specs:
        p = ROOT / spec
        files = [p] if p.is_file() else sorted(p.rglob(f"*{ext}")) if p.is_dir() else []
        if not files:
            raise SystemExit(f"ERROR scope path missing {spec}")
        for f in files:
            rel = f.relative_to(ROOT).as_posix()
            if set(f.relative_to(ROOT).parts) & EXCL_PARTS or f.name.startswith("test_"):
                continue
            if any(rel == e or rel.startswith(e + "/") for e in excl):
                continue
            out.add(rel)
    return sorted(out)


def section(text: str, title: str) -> list[str] | None:
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.strip() == f"## {title}":
            body = []
            for nxt in lines[i + 1:]:
                if nxt.startswith("## "):
                    break
                body.append(nxt)
            return body
    return None


def check(row: str, md: Path, run_probes: bool) -> list[str]:
    errors: list[str] = []
    if not md.is_file():
        return [f"ERROR no area file {md}"]
    text = md.read_text(encoding="utf-8")
    mods = section(text, "Modules read")
    if mods is None:
        errors.append("ERROR no section ## Modules read")
        mods = []
    table = "\n".join(line for line in mods if line.lstrip().startswith("|"))
    files = scope_files(row)
    for rel in files:
        if not re.search(r"(?<![\w/.-])" + re.escape(rel) + r"(?![\w/.-])", table):
            errors.append(f"ERROR missing module {rel}")
    defects = section(text, "Defects")
    if defects is None:
        errors.append("ERROR no section ## Defects")
        defects = []
    rows = [line for line in defects if DEFECT_RE.match(line.strip())]
    seen: set[str] = set()
    n_repro = 0
    for line in rows:
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        did = cells[0]
        if did in seen:
            errors.append(f"ERROR {did} duplicate id")
        seen.add(did)
        if len(cells) < 6:
            errors.append(f"ERROR {did} needs 6 cells, has {len(cells)}")
            continue
        cls, loc, sev, repro = cells[1], cells[2], cells[3], cells[4]
        if cls not in {str(k) for k in range(1, 8)}:
            errors.append(f"ERROR {did} class {cls!r} not 1-7")
        if sev not in SEVERITIES:
            errors.append(f"ERROR {did} severity {sev!r}")
        m = re.fullmatch(r"(.+?):(\d+)", loc)
        if not m:
            errors.append(f"ERROR {did} location {loc!r} not file:line")
        else:
            f = ROOT / m.group(1)
            if not f.is_file():
                errors.append(f"ERROR {did} no file {m.group(1)}")
            elif int(m.group(2)) > len(f.read_text(encoding="utf-8", errors="replace").splitlines()):
                errors.append(f"ERROR {did} line {m.group(2)} past end of {m.group(1)}")
        if repro == "UNREPRODUCED":
            continue
        probe = f"audit/logic_20261213/probes/{row}/{did}.py"
        if repro != probe:
            errors.append(f"ERROR {did} repro {repro!r} is neither UNREPRODUCED nor {probe}")
            continue
        if not (ROOT / probe).is_file():
            errors.append(f"ERROR {did} probe missing {probe}")
            continue
        n_repro += 1
        if run_probes:
            try:
                r = subprocess.run([sys.executable, "-X", "utf8", probe], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8", errors="replace", timeout=120,
                                   env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"})
            except subprocess.TimeoutExpired:
                errors.append(f"ERROR {did} probe timeout")
                continue
            if r.returncode != 0 or not any(x.startswith(f"REPRO {did}") for x in r.stdout.splitlines()):
                errors.append(f"ERROR {did} probe exit={r.returncode}, no 'REPRO {did}' line")
    if not rows and not any(line.strip() == "none" for line in defects):
        errors.append("ERROR ## Defects has no D<n> row and no line 'none'")
    if not errors:
        print(f"OK area {row}: {len(files)} modules read, {len(rows)} defects "
              f"({n_repro} reproduced, {len(rows) - n_repro} unreproduced)")
    return errors


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in SCOPE:
        print(f"usage: check_area.py <{'|'.join(SCOPE)}> [--md <path>] [--no-probes] [--list]")
        return 2
    row = argv[0]
    if "--list" in argv:
        print("\n".join(scope_files(row)))
        return 0
    md = ROOT / "audit/logic_20261213/areas" / f"{row}.md"
    if "--md" in argv:
        md = Path(argv[argv.index("--md") + 1])
    errors = check(row, md, "--no-probes" not in argv)
    for e in errors:
        print(e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
