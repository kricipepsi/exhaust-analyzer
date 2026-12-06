"""Fix-plan sourcing sheets (T-AUD-60 and later): check one sheet against the triage and the fetched sources.

Usage: python -I sourcing_check.py --sheet sourcing/G1a.csv --pairs P015 P016 ... --sources <dir>

Checks: the header is FIELDS; the pair set equals --pairs, one row each; verdict is one of VERDICTS; a sourced row
(verdict CODE, WIKI, BOTH or NONE) has a URL, a quote and a source_file in --sources whose text holds the quote
(whitespace and case folded); an UNSOURCED row has an empty quote and a note. Prints one ERROR line per defect, then
`SOURCING OK <sheet> rows N` or `SOURCING FAIL <sheet> errors N`; exit 0 or 1.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

FIELDS = ["pair_id", "sourced_value", "unit", "condition", "url", "quote", "source_file", "verdict", "note"]
VERDICTS = {"CODE", "WIKI", "BOTH", "NONE", "UNSOURCED"}


def fold(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().casefold()


def check(rows: list[dict[str, str]], pairs: list[str], src: Path) -> list[str]:
    errs: list[str] = []
    ids = Counter(r["pair_id"] for r in rows)
    errs += [f"ERROR {p}: {k} rows" for p, k in ids.items() if k > 1]
    errs += [f"ERROR missing pair {p}" for p in pairs if p not in ids]
    errs += [f"ERROR pair {p} is not in --pairs" for p in ids if p not in pairs]
    for r in rows:
        p, v = r["pair_id"], r["verdict"]
        if v not in VERDICTS:
            errs.append(f"ERROR {p}: verdict {v!r} not in {sorted(VERDICTS)}")
            continue
        if v == "UNSOURCED":
            if r["quote"].strip() or not r["note"].strip():
                errs.append(f"ERROR {p}: UNSOURCED needs an empty quote and a note")
            continue
        for f in ("sourced_value", "url", "quote", "source_file"):
            if not r[f].strip():
                errs.append(f"ERROR {p}: {f} empty for verdict {v}")
        f = src / r["source_file"]
        if not f.is_file():
            errs.append(f"ERROR {p}: source_file {r['source_file']!r} not in {src}")
        elif fold(r["quote"]) not in fold(f.read_text(encoding="utf-8", errors="replace")):
            errs.append(f"ERROR {p}: quote not found in {r['source_file']}: {r['quote'][:60]!r}")
        elif r["url"].strip() not in f.read_text(encoding="utf-8", errors="replace"):
            errs.append(f"ERROR {p}: url not found in {r['source_file']}")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--pairs", nargs="+", required=True)
    ap.add_argument("--sources", required=True)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    with open(a.sheet, encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        if rd.fieldnames != FIELDS:
            print(f"ERROR header {rd.fieldnames} != {FIELDS}")
            return 1
        rows = list(rd)
    errs = check(rows, a.pairs, Path(a.sources))
    for e in errs:
        print(e)
    print(dict(Counter(r["verdict"] for r in rows)))
    print(f"SOURCING {'FAIL' if errs else 'OK'} {a.sheet} {'errors' if errs else 'rows'} {len(errs) or len(rows)}")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
