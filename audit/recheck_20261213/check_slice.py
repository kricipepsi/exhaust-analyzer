"""T-AUD-661..668: check one findings-recheck slice csv against FINDINGS.md (Cowork tool; read-only).

Usage: python -I check_slice.py <slice>    slice: C1 | C2_C4 | C3 | C5_C6 | D1 | D2 | D3_R0 | P1-P5
Checks: one row per finding id of the slice, no other id; verdict in VERDICTS; current_location and evidence filled;
fix_commit filled for FIXED. Exit 0 with "OK slice <slice>: N findings; <verdict counts>", else 1 with ERROR lines.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINDINGS = HERE.parent / "FINDINGS.md"
FIELDS = ["finding_id", "severity", "verdict", "current_location", "evidence", "fix_commit", "note"]
VERDICTS = {"FIXED", "STILL_PRESENT", "PARTLY", "OBSOLETE"}
SLICES = {"C1": ("F-C1",), "C2_C4": ("F-C2", "F-C4"), "C3": ("F-C3",), "C5_C6": ("F-C5", "F-C6"), "D1": ("F-D1",),
          "D2": ("F-D2",), "D3_R0": ("F-D3", "R0", "R1-L1"), "P1-P5": ("F-P1", "F-P2", "F-P3", "F-P4", "F-P5")}
ROW_RE = re.compile(r"^\| ([A-Z][A-Z0-9]*-[A-Z0-9-]+) \| (HIGH|MEDIUM|LOW) \|", re.M)


def family(fid: str) -> str:
    return fid if fid == "R1-L1" else fid.rsplit("-", 1)[0]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2 or sys.argv[1] not in SLICES:
        print(f"usage: check_slice.py {{{'|'.join(SLICES)}}}")
        return 2
    name = sys.argv[1]
    want = {m[1]: m[2] for m in ROW_RE.finditer(FINDINGS.read_text(encoding="utf-8")) if family(m[1]) in SLICES[name]}
    path = HERE / f"findings_{name}.csv"
    if not path.exists():
        print(f"ERROR {path.name} missing")
        return 1
    with path.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        rows = list(rd)
        header = rd.fieldnames
    errors = [] if header == FIELDS else [f"ERROR header {header} != {FIELDS}"]
    seen = Counter(r["finding_id"] for r in rows)
    errors += [f"ERROR {k}: {n} rows" for k, n in seen.items() if n > 1]
    errors += [f"ERROR {k}: not a finding of slice {name}" for k in seen if k not in want]
    errors += [f"ERROR {k}: no row" for k in want if k not in seen]
    for r in rows:
        k = r["finding_id"]
        if r["verdict"] not in VERDICTS:
            errors.append(f"ERROR {k}: verdict {r['verdict']!r} not in {sorted(VERDICTS)}")
        if k in want and r["severity"] != want[k]:
            errors.append(f"ERROR {k}: severity {r['severity']!r}, FINDINGS.md {want[k]!r}")
        for col in ("current_location", "evidence"):
            if not r[col].strip():
                errors.append(f"ERROR {k}: empty {col}")
        if r["verdict"] == "FIXED" and not r["fix_commit"].strip():
            errors.append(f"ERROR {k}: FIXED with no fix_commit")
    if errors:
        print("\n".join(errors))
        return 1
    counts = Counter(r["verdict"] for r in rows)
    print(f"OK slice {name}: {len(rows)} findings; " + ", ".join(f"{v} {counts[v]}" for v in sorted(counts)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
