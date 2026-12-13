"""T-GASA-WIKIAUDIT: list every digit-bearing line of the audited GASLab documents as a candidate (Cowork tool).

Writes candidates.csv beside this file: one row per line that holds a digit. A line whose digits all sit in
non-domain tokens (section numbers, file prefixes, dates, versions, finding / task / ADR ids, anchors, list markers)
gets auto=NON_DOMAIN and needs no claims.csv row. Every other candidate needs at least one claims.csv row.
Run from anywhere: python -I extract_candidates.py
Coverage (T-AUD-648, writes nothing): python -I extract_candidates.py coverage
"""
from __future__ import annotations

import csv
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]  # repo/labs/gaslab
FILES = sorted(p.relative_to(LAB).as_posix() for p in (LAB / "wiki").glob("*.md")) + [
    "docs/GAS_VOCABULARY.md",
    "gaslab/data/gas_lab_ontology.yaml",
]

# Tokens that carry digits but no domain value. Stripped before the "any digit left?" test.
NON_DOMAIN = [
    r"\{#[^}]*\}",                                  # markdown anchors {#GAS_HC}
    r"\b(?:F|T|R|M|L|H)-[A-Z0-9]+(?:-[A-Za-z0-9]+)*",  # finding / task ids F-C2-14, T-GASA-7
    r"\bADR-\d+\b",
    r"\b20\d\d-\d\d-\d\d\b",                        # ISO dates
    r"\bv\d+(?:\.\d+)*\b",                          # versions v2.1
    r"\b\d\d[ab]?_[a-z_]+(?:\.md)?\b",              # wiki file names 03_five_gases_reference
    r"§\s*\d+(?:\.\d+)*",                           # section refs
    r"\bGASWIKI-\d+[A-Z]?\b",
    r"^\s*#+\s*\d+(?:\.\d+)*[a-z]?\b",              # heading numbers "## 3.1"
    r"^\s*\d+\.\s",                                 # ordered-list markers "1. "
    r"\bchunk\s+\d+\b",
]
NON_DOMAIN_RE = re.compile("|".join(NON_DOMAIN))


def rows() -> list[dict]:
    """Pure core: every digit-bearing line of FILES as a candidate row (ids in file order)."""
    out = []
    for rel in FILES:
        text = (LAB / rel).read_text(encoding="utf-8").splitlines()
        for n, line in enumerate(text, 1):
            if not re.search(r"\d", line):
                continue
            stripped = NON_DOMAIN_RE.sub(" ", line)
            auto = "" if re.search(r"\d", stripped) else "NON_DOMAIN"
            sha = hashlib.sha1(line.encode("utf-8")).hexdigest()[:10]
            out.append({"cand_id": f"C{len(out) + 1:04d}", "file": rel, "line": n, "sha": sha, "auto": auto,
                        "text": line.strip()})
    return out


def coverage() -> int:
    """T-AUD-648: list domain lines a fresh extract finds that candidates.csv lacks (file, line, sha). Exit 1 on a gap."""
    sys.stdout.reconfigure(encoding="utf-8")
    with (HERE / "candidates.csv").open(encoding="utf-8", newline="") as fh:
        have = {(r["file"], r["line"], r["sha"]) for r in csv.DictReader(fh)}
    miss = [r for r in rows() if not r["auto"] and (r["file"], str(r["line"]), r["sha"]) not in have]
    for r in miss:
        print(f"MISSING {r['file']}:{r['line']} {r['text']}")
    print(f"COVERAGE {'GAP' if miss else 'OK'} missing {len(miss)}")
    return 1 if miss else 0


def main() -> None:
    if sys.argv[1:] == ["coverage"]:
        sys.exit(coverage())
    if sys.argv[1:]:
        print("usage: python -I extract_candidates.py [coverage]", file=sys.stderr)
        sys.exit(2)
    found = rows()
    out = HERE / "candidates.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["cand_id", "file", "line", "sha", "auto", "text"], lineterminator="\n")
        w.writeheader()
        w.writerows(found)
    auto = sum(1 for r in found if r["auto"])
    print(f"candidates {len(found)} auto_non_domain {auto} to_classify {len(found) - auto}")


if __name__ == "__main__":
    main()
