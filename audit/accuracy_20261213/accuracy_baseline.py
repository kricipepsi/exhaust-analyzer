"""Diagnostic accuracy baseline of the wired v7 petrol corpus (T-AUD-680).

Stdlib only. Two modes, run from anywhere with the clone's venv:

    python -I -B audit/accuracy_20261213/accuracy_baseline.py build [--report PATH]
    python -I -B audit/accuracy_20261213/accuracy_baseline.py check [--report PATH]

`build` runs `apps/wired/v7/run_suite.py`, reads the newest `runs/<ts>/results.json` and writes the report.
`check` re-reads the report and the run it names, recomputes every total and table cell, and prints one
`ERROR ...` line per difference (exit 1) or the OK line (exit 0).
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[2]
V7 = REPO / "apps" / "wired" / "v7"
RUN_SUITE = V7 / "run_suite.py"
CASES_CSV = V7 / "data" / "cases_petrol_v7.csv"
RUNS_DIR = V7 / "runs"
DEFAULT_REPORT = REPO / "audit" / "ACCURACY_BASELINE_20261213.md"
SUITE_TIMEOUT_S = 240  # task limit: no command runs longer than 5 minutes

REBUILD_CMD = "C:/4DApp/.venv/Scripts/python.exe -I -B audit/accuracy_20261213/accuracy_baseline.py build"
CHECK_CMD = "C:/4DApp/.venv/Scripts/python.exe -I -B audit/accuracy_20261213/accuracy_baseline.py check"

SEC_TOTALS = "Totals"
SEC_FAMILY = "Per expected family"
SEC_CONFUSION = "Confusion: expected family (rows) x named family (columns)"
SEC_FAILING = "Failing cases (fault_family FAIL)"

Table = list[list[str]]


def is_accuracy_case(result: dict[str, Any]) -> bool:
    """R1: `accuracy_excluded` false and `category` not `characterization`."""
    return not result.get("accuracy_excluded") and result.get("category") != "characterization"


def named_family(result: dict[str, Any]) -> str:
    """R2: `verdict.fault_family`; empty or missing -> `none`."""
    verdict = result.get("verdict") or {}
    return verdict.get("fault_family") or "none"


def fmt_conf(value: Any) -> str:
    return f"{value:.2f}" if isinstance(value, (int, float)) else "n/a"


def top3(result: dict[str, Any]) -> str:
    verdict = result.get("verdict") or {}
    items = [f"{verdict.get('fault_code') or 'none'} ({fmt_conf(verdict.get('confidence_score'))})"]
    for sib in (verdict.get("differential_siblings") or [])[:2]:
        items.append(f"{sib.get('fault_id') or 'none'} ({fmt_conf(sib.get('confidence_score'))})")
    return ", ".join(items)


def load_expected_families() -> dict[str, str]:
    with open(CASES_CSV, encoding="utf-8", newline="") as f:
        return {row["case_id"]: row["expected_fault_family"].strip() for row in csv.DictReader(f)}


def load_run(run_id: str) -> dict[str, Any]:
    with open(RUNS_DIR / run_id / "results.json", encoding="utf-8") as f:
        return json.load(f)


def newest_run_id() -> str | None:
    runs = sorted(p.name for p in RUNS_DIR.iterdir() if (p / "results.json").is_file()) if RUNS_DIR.is_dir() else []
    return runs[-1] if runs else None


def compute(run: dict[str, Any], expected: dict[str, str]) -> dict[str, Any]:
    """Recompute every total and table of the report from one run and the corpus csv."""
    cases = []
    for r in run["results"]:
        if not is_accuracy_case(r):
            continue
        dims = r.get("dimensions") or {}
        cases.append({
            "case_id": r["case_id"],
            "expected": expected.get(r["case_id"]) or "none",
            "named": named_family(r),
            "all_pass": r.get("outcome") == "PASS",
            "family": dims.get("fault_family", "NA"),
            "fault_code": dims.get("fault_code", "NA"),
            "top3": top3(r),
        })

    per_fam: dict[str, list[int]] = {}
    for c in cases:
        row = per_fam.setdefault(c["expected"], [0, 0, 0, 0, 0])
        row[0] += 1
        row[1] += c["all_pass"]
        row[2] += c["family"] == "PASS"
        row[3] += c["family"] == "FAIL"
        row[4] += c["fault_code"] == "FAIL"
    fam_order = sorted(per_fam, key=lambda fam: (-per_fam[fam][0], fam))
    family_table: Table = [["family", "cases", "all-dims PASS", "family PASS", "family FAIL", "fault_code FAIL"]]
    family_table += [[fam, *map(str, per_fam[fam])] for fam in fam_order]
    family_table.append(["total", *(str(sum(per_fam[fam][i] for fam in fam_order)) for i in range(5))])

    named_order = sorted({c["named"] for c in cases})
    confusion: Table = [["expected \\ named", *named_order]]
    for fam in fam_order:
        counts = [sum(1 for c in cases if c["expected"] == fam and c["named"] == n) for n in named_order]
        confusion.append([fam, *map(str, counts)])

    failing = sorted((c for c in cases if c["family"] == "FAIL"), key=lambda c: (c["expected"], c["case_id"]))
    failing_table: Table = [["case_id", "expected", "named", "fault_code", "top-3"]]
    failing_table += [[c["case_id"], c["expected"], c["named"], c["fault_code"], c["top3"]] for c in failing]

    totals: Table = [
        ["total", "value"],
        ["accuracy cases", str(len(cases))],
        ["all-dims PASS", str(sum(c["all_pass"] for c in cases))],
        ["fault_family FAIL", str(sum(c["family"] == "FAIL" for c in cases))],
        ["expected families", str(len(per_fam))],
        ["total_run", str(run["total_run"])],
        ["crashes", str(run["crashes"])],
    ]
    return {SEC_TOTALS: totals, SEC_FAMILY: family_table, SEC_CONFUSION: confusion, SEC_FAILING: failing_table}


def md_table(table: Table) -> list[str]:
    lines = ["| " + " | ".join(table[0]) + " |", "|" + "|".join("---" for _ in table[0]) + "|"]
    lines += ["| " + " | ".join(row) + " |" for row in table[1:]]
    return lines


def render(run_id: str, sha: str, tables: dict[str, Table]) -> str:
    lines = [
        "# Accuracy baseline 2026-12-13: wired v7 petrol corpus",
        "",
        f"- Tip: `{sha}`",
        f"- Run: `{run_id}` (`apps/wired/v7/runs/{run_id}/results.json`, git-ignored)",
        f"- Rebuild (from `C:/4DApp/repo`): `{REBUILD_CMD}`",
        f"- Check: `{CHECK_CMD}`",
        "- Accuracy case: `accuracy_excluded` false and `category` not `characterization`. Expected family:"
        " `expected_fault_family` in `apps/wired/v7/data/cases_petrol_v7.csv`. Named family:"
        " `verdict.fault_family` (empty -> `none`).",
        "- Top-3: `verdict.fault_code` (`verdict.confidence_score`), then the first two"
        " `verdict.differential_siblings[].fault_id` (`confidence_score`).",
        "",
    ]
    for name, table in tables.items():
        lines += [f"## {name}", "", *md_table(table), ""]
    return "\n".join(lines)


def parse_report(text: str) -> tuple[str | None, dict[str, Table]]:
    m = re.search(r"^- Run: `([^`]+)`", text, re.M)
    sections: dict[str, Table] = {}
    current: Table | None = None
    for line in text.splitlines():
        if line.startswith("## "):
            current = sections.setdefault(line[3:].strip(), [])
        elif current is not None and line.startswith("|") and not line.startswith("|---"):
            current.append([cell.strip() for cell in line.strip().strip("|").split("|")])
    return (m.group(1) if m else None), sections


def compare(expected: dict[str, Table], found: dict[str, Table]) -> list[str]:
    errors = []
    for name, want in expected.items():
        got = found.get(name)
        if got is None:
            errors.append(f"ERROR section missing: {name}")
            continue
        header = want[0]
        if not got or got[0] != header:
            errors.append(f"ERROR {name} header: report {got[0] if got else None}, recomputed {header}")
            continue
        # Rows are keyed on their first cell (family, case_id or total name), which is unique in every table.
        want_rows = {row[0]: row for row in want[1:]}
        got_rows = {row[0]: row for row in got[1:]}
        for label in want_rows.keys() - got_rows.keys():
            errors.append(f"ERROR {name} row {label}: missing from report")
        for label in got_rows.keys() - want_rows.keys():
            errors.append(f"ERROR {name} row {label}: in report, not recomputed")
        for label, wrow in want_rows.items():
            grow = got_rows.get(label)
            if grow is None:
                continue
            if len(grow) != len(wrow):
                errors.append(f"ERROR {name} row {label}: {len(grow)} cells in report, {len(wrow)} recomputed")
                continue
            for col, wcell, gcell in zip(header, wrow, grow):
                if wcell != gcell:
                    errors.append(f"ERROR {name} row {label} col {col}: report {gcell!r}, recomputed {wcell!r}")
        if len(got) - 1 != len(got_rows):
            errors.append(f"ERROR {name}: duplicate row labels in report")
        elif want_rows.keys() == got_rows.keys() and list(want_rows) != list(got_rows):
            errors.append(f"ERROR {name}: row order differs from the recomputed sort")
    return errors


def sum_checks(run: dict[str, Any], found: dict[str, Table]) -> list[str]:
    """The report's per-family rows must sum to the `results.json` totals."""
    table = found.get(SEC_FAMILY) or []
    rows = [r for r in table[1:] if r and r[0] != "total"]
    want = {
        "cases": run["accuracy"]["total"],
        "all-dims PASS": run["accuracy"]["passed"],
        "family FAIL": run["failures_by_dimension"].get("fault_family", 0),
        "fault_code FAIL": run["failures_by_dimension"].get("fault_code", 0),
    }
    errors = []
    header = table[0] if table else []
    for col, total in want.items():
        if col not in header:
            errors.append(f"ERROR {SEC_FAMILY}: column {col!r} missing")
            continue
        idx = header.index(col)
        try:
            got = sum(int(r[idx]) for r in rows)
        except (ValueError, IndexError):
            errors.append(f"ERROR {SEC_FAMILY}: column {col!r} holds a non-integer cell")
            continue
        if got != total:
            errors.append(f"ERROR {SEC_FAMILY} sum of {col!r} is {got}, results.json total is {total}")
    return errors


def git_sha() -> str:
    git = shutil.which("git")
    if git is None:
        return "ABSENT (git not on PATH)"
    # Fixed argv, no shell, no outside input.
    out = subprocess.run([git, "rev-parse", "--short=8", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True)  # noqa: S603
    return out.stdout.strip()


def cmd_build(report: Path) -> int:
    before = newest_run_id()
    # Fixed argv (this interpreter + the tracked run_suite.py), no shell, no outside input.
    proc = subprocess.run(  # noqa: S603
        [sys.executable, "-B", str(RUN_SUITE)], cwd=V7, capture_output=True, text=True, timeout=SUITE_TIMEOUT_S
    )
    run_id = newest_run_id()
    if proc.returncode != 0 or run_id is None or run_id == before:
        print(f"ERROR run_suite.py exit {proc.returncode}, newest run {run_id} (before {before})")
        print("\n".join(proc.stderr.splitlines()[-5:]))
        return 1
    tables = compute(load_run(run_id), load_expected_families())
    report.write_text(render(run_id, git_sha(), tables), encoding="utf-8", newline="\n")
    print(f"wrote {report} from run {run_id}")
    return 0


def cmd_check(report: Path) -> int:
    if not report.is_file():
        print(f"ERROR report missing: {report}")
        return 1
    run_id, found = parse_report(report.read_text(encoding="utf-8"))
    if run_id is None or not (RUNS_DIR / run_id / "results.json").is_file():
        print(f"ERROR run named by the report not found: {run_id}")
        return 1
    run = load_run(run_id)
    tables = compute(run, load_expected_families())
    errors = compare(tables, found) + sum_checks(run, found)
    totals = dict((r[0], r[1]) for r in tables[SEC_TOTALS][1:])
    if totals["accuracy cases"] != str(run["accuracy"]["total"]):
        errors.append(f"ERROR population: R1 gives {totals['accuracy cases']}, results.json {run['accuracy']['total']}")
    if totals["all-dims PASS"] != str(run["accuracy"]["passed"]):
        errors.append(f"ERROR passed: recomputed {totals['all-dims PASS']}, results.json {run['accuracy']['passed']}")
    for line in errors:
        print(line)
    if errors:
        return 1
    print(f"OK accuracy baseline: {totals['accuracy cases']} cases, {totals['all-dims PASS']} passed,"
          f" {totals['expected families']} families")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Accuracy baseline of the wired v7 petrol corpus.")
    parser.add_argument("mode", choices=["build", "check"])
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    args = parser.parse_args(argv)
    return cmd_build(args.report) if args.mode == "build" else cmd_check(args.report)


if __name__ == "__main__":
    sys.exit(main())
