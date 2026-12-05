"""T-AUD-27..46: cross-check code claims against a wiki claim register (Cowork tool).

Draft:  python -I crosscheck.py draft --code claims_gaslab.csv --wiki <wiki claims.csv> [<more registers> ...]
                                      [--closing <closing.csv>] --out crosscheck_gaslab.csv
Check:  python -I crosscheck.py check --code claims_gaslab.csv --wiki <wiki claims.csv> [...] --sheet crosscheck_gaslab.csv

--prefix keeps only the code claims whose file starts with that path (one lab of claims_rest.csv); same_as
chains still resolve through the whole claims file. --wiki takes one or more claim registers (the GASLab wiki W, a lab register CW/TW/OW/...); their ids must not
collide. draft writes one row per domain code claim (class != NON_DOMAIN), in claims order. A code claim whose
same_as names an earlier code claim takes that claim's link (T-AUD-30). It follows the same_as chain through the
wiki registers to its root; when a closing register names a claim on the chain, that claim's
status and closing value replace the wiki value. Verdicts it can decide:
  MATCH     the code value's numbers equal the (closing) wiki value's numbers, or are a subset of them (one element
            of a list, one end of a range; the note says so)
  MISMATCH  a closing FIX_* value whose numbers differ from the code value
  RULE      anything else: no wiki link, numbers differ from an unclosed wiki value, or a suspect text. A human rules it.
check passes when every domain code claim appears exactly once, in order, no RULE is left, every verdict is in
VERDICTS, every wiki_claim exists in the wiki register, and every row but MATCH carries a note.
Exit 0 with a last line "CROSSCHECK OK ..." on a pass; exit 1 with one "ERROR" line per defect otherwise.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

FIELDS = ["claim_id", "file", "line", "quantity", "code_value", "unit", "condition", "wiki_claim", "wiki_value",
          "closing_status", "verdict", "note"]
VERDICTS = {"MATCH", "MISMATCH", "CODE_ONLY", "INTERNAL"}
NUM_RE = re.compile(r"[-−]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def nums(s: str) -> list[float]:
    """The numbers in a value text, signs kept ('−' read as '-'); ranges give both ends."""
    out = []
    for n in NUM_RE.findall(s.replace("−", "-")):
        out.append(float(n))
    if "±" in s:  # '± 8' states both ends
        out += [-abs(x) for x in out]
    return sorted(set(out))


def read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def chain_root(wid: str, wiki: dict[str, dict[str, str]], closing: dict[str, dict[str, str]]
               ) -> tuple[str, dict[str, str] | None]:
    """Follow same_as from wid; return the first claim the closing register names, else the root claim."""
    seen: list[str] = []
    while wid in wiki and wid not in seen:
        seen.append(wid)
        if wid in closing:
            return wid, closing[wid]
        wid = wiki[wid].get("same_as", "").split(";")[0].strip()
    return (seen[-1] if seen else ""), None


def draft(code: list[dict[str, str]], wiki: dict[str, dict[str, str]], closing: dict[str, dict[str, str]],
          prefix: str = "") -> list[dict[str, str]]:
    rows = []
    by_id = {c["claim_id"]: c for c in code}
    for c in code:
        if c["class"] == "NON_DOMAIN" or not c["file"].startswith(prefix):
            continue
        row = {k: "" for k in FIELDS}
        row.update(claim_id=c["claim_id"], file=c["file"], line=c["line"], quantity=c["quantity"],
                   code_value=c["value"], unit=c["unit"], condition=c["condition"])
        link = c.get("same_as", "").split(";")[0].strip()
        seen: set[str] = set()
        while link in by_id and link not in seen:  # an earlier code claim: take its link
            seen.add(link)
            link = by_id[link].get("same_as", "").split(";")[0].strip()
        if link not in wiki:
            sus = c.get("suspect", "").strip()
            row.update(verdict="RULE", note="no wiki link" + (f"; suspect: {sus}" if sus else ""))
            rows.append(row)
            continue
        root, clo = chain_root(link, wiki, closing)
        row["wiki_claim"] = root
        if clo is not None:
            row["closing_status"] = clo["status"]
            value = clo["closing_value"] if clo["status"].startswith("FIX") else clo["claimed_value"]
        else:
            value = wiki[root]["value"] if root in wiki else ""
        row["wiki_value"] = value
        same = nums(value) == nums(c["value"]) and bool(nums(value))
        part = not same and bool(nums(c["value"])) and set(nums(c["value"])) <= set(nums(value))
        if (same or part) and not c.get("suspect", "").strip():
            row.update(verdict="MATCH", note="code numbers are part of the wiki value" if part else "")
        elif clo is not None and clo["status"].startswith("FIX") and not same:
            row.update(verdict="MISMATCH", note=f"closing {clo['status']}: {clo.get('basis', '')}")
        else:
            row.update(verdict="RULE", note=f"suspect: {c.get('suspect', '')}" if c.get("suspect") else
                       "numbers differ from the wiki value")
        rows.append(row)
    return rows


def check(code: list[dict[str, str]], wiki: dict[str, dict[str, str]], sheet: list[dict[str, str]],
          prefix: str = "") -> list[str]:
    errors = []
    want = [c["claim_id"] for c in code if c["class"] != "NON_DOMAIN" and c["file"].startswith(prefix)]
    got = [r.get("claim_id", "") for r in sheet]
    if got != want:
        dup = [k for k, n in Counter(got).items() if n > 1]
        missing = sorted(set(want) - set(got))
        extra = sorted(set(got) - set(want))
        errors.append(f"ERROR coverage: missing {missing[:10]} extra {extra[:10]} duplicate {dup[:10]}"
                      + ("" if missing or extra or dup else " (order differs from the claims file)"))
    for r in sheet:
        cid = r.get("claim_id", "?")
        if list(r.keys()) != FIELDS:
            errors.append(f"ERROR {cid}: header is not {','.join(FIELDS)}")
            break
        v = r["verdict"]
        if v not in VERDICTS:
            errors.append(f"ERROR {cid}: verdict {v!r} not in {sorted(VERDICTS)}")
        if r["wiki_claim"] and r["wiki_claim"] not in wiki:
            errors.append(f"ERROR {cid}: wiki_claim {r['wiki_claim']} not in the wiki register")
        if v == "MATCH" and not r["wiki_claim"]:
            errors.append(f"ERROR {cid}: MATCH needs a wiki_claim")
        if v != "MATCH" and not r["note"].strip():
            errors.append(f"ERROR {cid}: {v} needs a note")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["draft", "check"])
    ap.add_argument("--code", type=Path, required=True)
    ap.add_argument("--wiki", type=Path, nargs="+", required=True)
    ap.add_argument("--closing", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--sheet", type=Path)
    ap.add_argument("--prefix", default="", help="only code claims whose file starts with this path (T-AUD-33)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    code = read(a.code)
    wiki: dict[str, dict[str, str]] = {}
    for p in a.wiki:
        for w in read(p):
            if w["claim_id"] in wiki:
                print(f"ERROR claim_id {w['claim_id']} is in more than one --wiki register")
                return 1
            wiki[w["claim_id"]] = w
    if a.mode == "draft":
        if a.out is None:
            ap.error("draft needs --out")
        closing = {c["claim_id"]: c for c in read(a.closing)} if a.closing else {}
        rows = draft(code, wiki, closing, a.prefix)
        with a.out.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print("DRAFT", a.out.name, dict(Counter(r["verdict"] for r in rows)))
        return 0
    if a.sheet is None:
        ap.error("check needs --sheet")
    sheet = read(a.sheet)
    errors = check(code, wiki, sheet, a.prefix)
    for e in errors:
        print(e)
    if errors:
        return 1
    print(f"CROSSCHECK OK {a.sheet.name} rows {len(sheet)} {dict(sorted(Counter(r['verdict'] for r in sheet).items()))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
