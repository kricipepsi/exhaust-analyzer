#!/usr/bin/env python3
"""T-AUD-682: Rank weakly sourced domain numbers by v7 corpus verdict count.

Joins FACTS.csv (PARTLY / DESIGN_PARAMETER) and FACT_MEMBERS.csv against
apps/wired/audit_tasks/codeaudit/claims_*.csv for claims in:
  - labs/comlab/registry/rules/*.json
  - labs/gaslab/gaslab/data/gas_lab_ontology.yaml
  - labs/comlab/registry/integration_shim.py

Runs every v7 corpus case once via wired.diagnose() to count winning rules and
GASLab chemical_state occurrences, then writes audit/SOURCE_STRENGTH_20261219.csv.
"""

from __future__ import annotations

import ast
import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

# Bootstrap repo paths so imports resolve against this worktree/clone.
REPO_ROOT = Path(__file__).resolve().parents[4]
_EXTRA_PATHS = (
    REPO_ROOT / "apps" / "wired",
    REPO_ROOT / "labs" / "comlab",
    REPO_ROOT / "labs" / "dnalab",
    REPO_ROOT / "labs" / "dtclab",
    REPO_ROOT / "labs" / "gaslab",
    REPO_ROOT / "labs" / "obdlab",
    REPO_ROOT / "labs" / "symptomlab",
    REPO_ROOT / "labs" / "vinlab",
)
for _p in reversed(_EXTRA_PATHS):
    _s = str(_p)
    if _s not in sys.path:
        sys.path.insert(0, _s)

import wired.composition as wired_composition  # noqa: E402
from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs  # noqa: E402
from wired.composition import diagnose  # noqa: E402

FACTS_CSV = REPO_ROOT / "labs" / "gaslab" / "audit_tasks" / "wikiaudit" / "FACTS.csv"
FACT_MEMBERS_CSV = (
    REPO_ROOT / "labs" / "gaslab" / "audit_tasks" / "wikiaudit" / "FACT_MEMBERS.csv"
)
CODEAUDIT_DIR = REPO_ROOT / "apps" / "wired" / "audit_tasks" / "codeaudit"
OUTPUT_CSV = REPO_ROOT / "audit" / "SOURCE_STRENGTH_20261219.csv"

RULES_PREFIX = "labs/comlab/registry/rules/"
ONTOLOGY_REL = "labs/gaslab/gaslab/data/gas_lab_ontology.yaml"
SHIM_REL = "labs/comlab/registry/integration_shim.py"
TARGET_STATUSES = frozenset({"PARTLY", "DESIGN_PARAMETER"})

_RULE_ID_RE = re.compile(r'"rule_id"\s*:\s*"([^"]+)"')
_YAML_ENTRY_RE = re.compile(r"^  ([A-Za-z0-9_]+):\s*(?:#.*)?$")
_YAML_SECTION_RE = re.compile(r"^([A-Za-z0-9_]+):\s*(?:#.*)?$")


@dataclass(frozen=True)
class MatchedClaim:
    fact_id: str
    status: str
    claim_class: str
    file: str
    line: int
    value: str
    unit: str


def _is_target_file(rel_path: str) -> bool:
    return (
        rel_path.startswith(RULES_PREFIX)
        or rel_path == ONTOLOGY_REL
        or rel_path == SHIM_REL
    )


def _load_facts(path: Path) -> dict[str, str]:
    facts: dict[str, str] = {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            facts[row["fact_id"].strip()] = row["status"].strip()
    return facts


def _load_code_claims(codeaudit_dir: Path) -> dict[tuple[str, str], dict[str, str]]:
    claims: dict[tuple[str, str], dict[str, str]] = {}
    for csv_path in sorted(codeaudit_dir.glob("claims_*.csv")):
        with csv_path.open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                claims[(csv_path.name, row["claim_id"].strip())] = row
    return claims


def _collect_matched_claims(
    facts: dict[str, str],
    members_path: Path,
    claims: dict[tuple[str, str], dict[str, str]],
) -> list[MatchedClaim]:
    matched: list[MatchedClaim] = []
    with members_path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            fact_id = row["fact_id"].strip()
            status = facts.get(fact_id)
            if status not in TARGET_STATUSES:
                continue
            register = row["register"].strip()
            claim_id = row["claim_id"].strip()
            claim = claims.get((register, claim_id))
            if claim is None:
                continue
            rel_file = claim["file"].strip().replace("\\", "/")
            if not _is_target_file(rel_file):
                continue
            line_str = claim["line"].strip()
            if not line_str.isdigit():
                continue
            matched.append(
                MatchedClaim(
                    fact_id=fact_id,
                    status=status,
                    claim_class=row["class"].strip() or claim.get("class", "").strip(),
                    file=rel_file,
                    line=int(line_str),
                    value=claim.get("value", "").strip(),
                    unit=claim.get("unit", "").strip(),
                )
            )
    return matched


def _index_rule_json(path: Path) -> list[tuple[int, int, str]]:
    """Return (start_line, end_line, rule_id) spans for each rule object."""
    lines = path.read_text(encoding="utf-8").splitlines()
    spans: list[tuple[int, int, str]] = []
    in_rules = False
    depth = 0
    obj_start: int | None = None
    cur_id: str | None = None

    for idx, line in enumerate(lines, 1):
        if not in_rules:
            if '"rules"' in line and "[" in line:
                in_rules = True
                depth = 0
            continue

        in_str = False
        escaped = False
        for ch in line:
            if escaped:
                escaped = False
                continue
            if ch == "\\" and in_str:
                escaped = True
                continue
            if ch == '"':
                in_str = not in_str
                continue
            if in_str:
                continue
            if ch == "{":
                if depth == 0:
                    obj_start = idx
                    cur_id = None
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0 and obj_start is not None:
                    if cur_id is not None:
                        spans.append((obj_start, idx, cur_id))
                    obj_start = None
                    cur_id = None
            elif ch == "]" and depth == 0:
                in_rules = False
                break

        if obj_start is not None and cur_id is None:
            m = _RULE_ID_RE.search(line)
            if m:
                cur_id = m.group(1)

    return spans


def _index_ontology_yaml(path: Path) -> list[tuple[int, int, str]]:
    """Return (start_line, end_line, state_or_entry) spans for gas_lab_ontology.yaml."""
    lines = path.read_text(encoding="utf-8").splitlines()
    spans: list[tuple[int, int, str]] = []
    cur_entry: str | None = None
    cur_start: int | None = None

    for idx, line in enumerate(lines, 1):
        sec_m = _YAML_SECTION_RE.match(line)
        if sec_m:
            if cur_entry is not None and cur_start is not None:
                spans.append((cur_start, idx - 1, cur_entry))
                cur_entry = None
                cur_start = None
            continue
        ent_m = _YAML_ENTRY_RE.match(line)
        if ent_m:
            if cur_entry is not None and cur_start is not None:
                spans.append((cur_start, idx - 1, cur_entry))
            cur_entry = ent_m.group(1)
            cur_start = idx

    if cur_entry is not None and cur_start is not None:
        spans.append((cur_start, len(lines), cur_entry))
    return spans


def _index_python_owners(
    path: Path,
) -> tuple[list[tuple[int, int, str]], dict[int, str]]:
    """Return function (start, end, name) spans and module-level assignment names."""
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    funcs: list[tuple[int, int, str]] = []
    module_assigns: dict[int, str] = {}

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            end_lineno = node.end_lineno if node.end_lineno is not None else node.lineno
            funcs.append((node.lineno, end_lineno, node.name))

    for stmt in tree.body:
        end_lineno = stmt.end_lineno if stmt.end_lineno is not None else stmt.lineno
        name: str | None = None
        if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
            name = stmt.target.id
        elif isinstance(stmt, ast.Assign):
            for target in stmt.targets:
                if isinstance(target, ast.Name):
                    name = target.id
                    break
        if name is not None:
            for ln in range(stmt.lineno, end_lineno + 1):
                module_assigns[ln] = f"<module>:{name}"

    return funcs, module_assigns


class OwnerResolver:
    """Resolve (file, line) to its owning rule_id, ontology state, or shim function."""

    def __init__(self, repo_root: Path) -> None:
        self._repo_root = repo_root
        self._rule_cache: dict[str, list[tuple[int, int, str]]] = {}
        self._ontology_spans: list[tuple[int, int, str]] | None = None
        self._shim_index: tuple[list[tuple[int, int, str]], dict[int, str]] | None = (
            None
        )

    def resolve(self, rel_file: str, line: int) -> str:
        if rel_file.startswith(RULES_PREFIX):
            spans = self._rule_cache.get(rel_file)
            if spans is None:
                spans = _index_rule_json(self._repo_root / rel_file)
                self._rule_cache[rel_file] = spans
            for start, end, rule_id in spans:
                if start <= line <= end:
                    return rule_id
            raise ValueError(f"No rule_id found for {rel_file}:{line}")

        if rel_file == ONTOLOGY_REL:
            if self._ontology_spans is None:
                self._ontology_spans = _index_ontology_yaml(self._repo_root / rel_file)
            for start, end, entry in self._ontology_spans:
                if start <= line <= end:
                    return entry
            raise ValueError(f"No ontology entry found for {rel_file}:{line}")

        if rel_file == SHIM_REL:
            if self._shim_index is None:
                self._shim_index = _index_python_owners(self._repo_root / rel_file)
            funcs, module_assigns = self._shim_index
            enclosing = [
                (end - start, name)
                for start, end, name in funcs
                if start <= line <= end
            ]
            if enclosing:
                enclosing.sort(key=lambda item: item[0])
                return enclosing[0][1]
            return module_assigns.get(line, "<module>")

        raise ValueError(f"Unsupported target file: {rel_file}")


def _run_v7_corpus(
    csv_path: Path,
) -> tuple[Counter[str], Counter[str], int, int]:
    """Run every v7 case once via diagnose(); return (rule_counts, state_counts, ran, skipped)."""
    rule_counts: Counter[str] = Counter()
    state_counts: Counter[str] = Counter()
    cases_ran = 0
    cases_skipped = 0

    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    orig_run_gaslab = wired_composition._run_gaslab
    captured_state: list[str | None] = [None]

    def _wrapped_run_gaslab(*args: Any, **kwargs: Any) -> Any:
        out = orig_run_gaslab(*args, **kwargs)
        if out is not None:
            captured_state[0] = getattr(out, "chemical_state", None)
        return out

    wired_composition._run_gaslab = _wrapped_run_gaslab
    try:
        for row in rows:
            raw_inputs = row_to_raw_inputs(row)
            captured_state[0] = None
            try:
                res = diagnose(
                    raw_inputs,
                    enable_fatal_gates=(row.get("tag", "").strip() == "invalid"),
                )
            except Exception:
                cases_skipped += 1
                continue

            cases_ran += 1
            verdict = res.diagnostic_verdict
            winner = verdict.fault_code if verdict is not None else None
            if winner:
                rule_counts[winner] += 1
            if captured_state[0]:
                state_counts[captured_state[0]] += 1
    finally:
        wired_composition._run_gaslab = orig_run_gaslab

    return rule_counts, state_counts, cases_ran, cases_skipped


def main() -> int:
    facts = _load_facts(FACTS_CSV)
    claims = _load_code_claims(CODEAUDIT_DIR)
    matched = _collect_matched_claims(facts, FACT_MEMBERS_CSV, claims)

    resolver = OwnerResolver(REPO_ROOT)
    rule_counts, state_counts, cases_ran, cases_skipped = _run_v7_corpus(
        DEFAULT_CSV_PATH
    )

    output_rows: list[tuple[int, int, str, str, int, dict[str, str]]] = []
    for item in matched:
        owner = resolver.resolve(item.file, item.line)
        if item.file.startswith(RULES_PREFIX):
            count_val = rule_counts.get(owner, 0)
            count_str = str(count_val)
            sort_group = 0
            sort_count = -count_val
        elif item.file == ONTOLOGY_REL:
            count_val = state_counts.get(owner, 0)
            count_str = str(count_val)
            sort_group = 0
            sort_count = -count_val
        else:
            count_str = "n/a"
            sort_group = 1
            sort_count = 0

        row_dict = {
            "fact_id": item.fact_id,
            "status": item.status,
            "class": item.claim_class,
            "file": item.file,
            "line": str(item.line),
            "owner": owner,
            "case_count": count_str,
            "value": item.value,
            "unit": item.unit,
        }
        output_rows.append(
            (sort_group, sort_count, item.fact_id, item.file, item.line, row_dict)
        )

    output_rows.sort(key=lambda r: (r[0], r[1], r[2], r[3], r[4]))

    fieldnames = [
        "fact_id",
        "status",
        "class",
        "file",
        "line",
        "owner",
        "case_count",
        "value",
        "unit",
    ]
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for entry in output_rows:
            writer.writerow(entry[5])

    kept_facts = len({item.fact_id for item in matched})
    print(f"T-AUD-682 source_strength summary: wrote {OUTPUT_CSV.relative_to(REPO_ROOT).as_posix()}")
    print(f"kept_facts={kept_facts} matched_rows={len(output_rows)}")
    print(f"v7_cases_run={cases_ran} v7_cases_skipped={cases_skipped} total_v7={cases_ran + cases_skipped}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
