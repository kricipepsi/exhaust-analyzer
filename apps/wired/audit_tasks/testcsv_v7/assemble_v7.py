"""Assemble the v7 petrol test CSV from the slice CSVs (Cowork inline, T-AUD-964, 2026-12-15).

Usage: python -I assemble_v7.py            write cases_petrol_master_v7.csv beside this file
       python -I assemble_v7.py --check    write nothing; exit 1 if the file on disk differs

Reads slices/S01.csv .. S18.csv in order. Two rows with the same input columns are one case: the first (slice order)
is kept and the later id is printed as a duplicate. `vin` and `vin_*` are left out of the key: v6 attached them per
row, not from the case document, so one document case under two VINs is one case (T-AUD-964 ruling). Same inputs
with different expected fields is a conflict: the script prints it and exits 1 without writing. Standard library only.
"""

from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "cases_petrol_master_v7.csv"
META = {"case_id", "description", "reasoning", "source_path", "source_trust", "rulings"}


def input_cols(header: list[str]) -> list[str]:
    return [c for c in header if c not in META and not c.startswith(("expected_", "vin"))]


def expected_cols(header: list[str]) -> list[str]:
    return [c for c in header if c.startswith("expected_")]


def assemble() -> tuple[list[str], list[dict], list[str], list[str]]:
    header: list[str] | None = None
    kept: dict[tuple, dict] = {}
    dups: list[str] = []
    conflicts: list[str] = []
    for nn in range(1, 19):
        path = HERE / "slices" / f"S{nn:02d}.csv"
        with path.open(encoding="utf-8-sig", newline="") as fh:
            rdr = csv.DictReader(fh)
            if header is None:
                header = list(rdr.fieldnames or [])
            elif list(rdr.fieldnames or []) != header:
                raise SystemExit(f"{path.name}: header differs from S01.csv")
            for row in rdr:
                key = tuple(row[c] for c in input_cols(header))
                first = kept.get(key)
                if first is None:
                    kept[key] = row
                elif all(first[c] == row[c] for c in expected_cols(header)):
                    dups.append(f"{row['case_id']} = {first['case_id']}")
                else:
                    conflicts.append(f"{row['case_id']} vs {first['case_id']}")
    assert header is not None
    return header, list(kept.values()), dups, conflicts


def render(header: list[str], rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=header, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv: list[str]) -> int:
    header, rows, dups, conflicts = assemble()
    for d in dups:
        print(f"duplicate {d}")
    for c in conflicts:
        print(f"CONFLICT {c} (same inputs, different expected fields)")
    if conflicts:
        return 1
    text = render(header, rows)
    if "--check" in argv:
        same = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print(f"rows {len(rows)} on-disk {'same' if same else 'DIFFERS'}")
        return 0 if same else 1
    OUT.write_text(text, encoding="utf-8", newline="")
    print(f"rows {len(rows)} written {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
