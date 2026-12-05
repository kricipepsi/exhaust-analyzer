"""T-AUD-53/54: check mismatch_triage.csv against triage_input.csv (Cowork tool).

Usage: python -I triage_check.py --input triage_input.csv --sheet mismatch_triage.csv --wiki <register.csv> [...]
           --first P001 --last P052

The sheet holds the input columns of each pair from --first to --last, unchanged and in input order, plus six triage
columns. Checks: the pair set equals the range; every input field equals the input; class is one of CLASSES; fix_side
fits the class (FIX_SIDES); gap, gap_reading and rationale are non-empty; reading_source is `none` or a claim id of a
--wiki register. Prints one ERROR line per defect, then `TRIAGE OK <sheet> rows N` or `TRIAGE FAIL <sheet> errors N`,
then the count per class. Exit 0 on OK, 1 on FAIL.
"""
import argparse
import collections
import csv
import sys

TRIAGE_FIELDS = ["class", "gap", "gap_reading", "reading_source", "fix_side", "rationale"]
FIX_SIDES = {"IMPACT": {"CODE", "WIKI"}, "ROUND": {"CODE", "WIKI"}, "TIER": {"NONE"}, "NOT_SAME": {"SHEET"}}


def read(path: str) -> tuple[list[str], list[dict[str, str]]]:
    with open(path, encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        return list(rd.fieldnames or []), list(rd)


def check(inp: list[dict[str, str]], in_fields: list[str], sheet: list[dict[str, str]], sh_fields: list[str],
          wiki_ids: set[str], first: str, last: str) -> list[str]:
    errs = []
    if sh_fields != in_fields + TRIAGE_FIELDS:
        errs.append(f"header {sh_fields} != input header + {TRIAGE_FIELDS}")
        return errs
    want = [r for r in inp if first <= r["pair_id"] <= last]
    if [r["pair_id"] for r in sheet] != [r["pair_id"] for r in want]:
        errs.append(f"pair ids differ from input range {first}..{last} (order included)")
    by_id = {r["pair_id"]: r for r in want}
    for r in sheet:
        pid = r["pair_id"]
        src = by_id.get(pid)
        if src is None:
            continue
        for f in in_fields:
            if r[f] != src[f]:
                errs.append(f"{pid}: input field {f} changed")
        cls = r["class"]
        if cls not in FIX_SIDES:
            errs.append(f"{pid}: class {cls!r} not in {sorted(FIX_SIDES)}")
        elif r["fix_side"] not in FIX_SIDES[cls]:
            errs.append(f"{pid}: fix_side {r['fix_side']!r} not allowed for {cls} ({sorted(FIX_SIDES[cls])})")
        for f in ("gap", "gap_reading", "rationale"):
            if not r[f].strip():
                errs.append(f"{pid}: {f} empty")
        rs = r["reading_source"].strip()
        if rs != "none" and any(x.strip() not in wiki_ids for x in rs.split(";")):
            errs.append(f"{pid}: reading_source {rs!r} is not `none` or wiki claim ids")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--wiki", nargs="+", required=True)
    ap.add_argument("--first", required=True)
    ap.add_argument("--last", required=True)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    in_fields, inp = read(a.input)
    sh_fields, sheet = read(a.sheet)
    wiki_ids = {r["claim_id"] for p in a.wiki for r in read(p)[1]}
    errs = check(inp, in_fields, sheet, sh_fields, wiki_ids, a.first, a.last)
    for e in errs:
        print("ERROR", e)
    print(f"TRIAGE {'FAIL' if errs else 'OK'} {a.sheet} {'errors' if errs else 'rows'} {len(errs) or len(sheet)}")
    print(dict(sorted(collections.Counter(r.get("class", "") for r in sheet).items())))
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
