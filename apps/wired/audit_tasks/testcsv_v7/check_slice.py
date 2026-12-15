"""Check one slice's verdict file and CSV against SPEC.md (e) and (a) (Cowork, T-AUD-937 follow-up, 2026-12-15).

Usage: python -I check_slice.py <nn>   (nn = 01..18)

Prints two lines: the verdict count against the SPEC (e) id list, then the CSV row problems. Standard library only.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V6 = Path("D:/4DLab/TestSuite/cases_petrol_master_v6.csv")
V7_ADDED = ("iat", "o2_upstream_voltage", "upstream_o2_type", "source_path", "source_trust", "rulings")
VERDICTS = ("VIABLE", "FIX", "DROP")
TRUST = ("primary-cited", "own-wiki-derived")
LINE_RE = re.compile(r"^\|\s*([^|\s]+)\s*\|\s*(VIABLE|FIX|DROP)\s*\|", re.M)


def slice_ids(spec_text: str, nn: str) -> list[str]:
    m = re.search(rf"^- \*\*S{nn}\*\* \([^)]*\): (.+)$", spec_text, re.M)
    if m is None:
        raise SystemExit(f"S{nn} not in SPEC.md (e)")
    return [x.strip() for x in m.group(1).split(",")]


def main(nn: str) -> int:
    ids = slice_ids((HERE / "SPEC.md").read_text(encoding="utf-8"), nn)
    md = HERE / "slices" / f"S{nn}.md"
    if not md.exists():
        print(f"S{nn}.md missing")
        return 1
    found = LINE_RE.findall(md.read_text(encoding="utf-8"))
    seen = [cid for cid, _ in found]
    verdict = dict(found)
    missing = [i for i in ids if i not in seen]
    dup = sorted({i for i in seen if seen.count(i) > 1})
    extra = [i for i in seen if i not in ids]
    print(f"verdicts {len(set(seen) & set(ids))}/{len(ids)} missing {len(missing)} dup {len(dup)} "
          f"extra {len(extra)}" + (f" {missing[:5]} {dup[:5]} {extra[:5]}" if missing or dup or extra else ""))

    with V6.open(encoding="utf-8-sig", newline="") as fh:
        header = [*next(csv.reader(fh)), *V7_ADDED]
    bad: list[str] = []
    path = HERE / "slices" / f"S{nn}.csv"
    if not path.exists():
        bad.append(f"S{nn}.csv missing")
    else:
        with path.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            if reader.fieldnames != header:
                bad.append("header differs from v6 + SPEC (a) columns")
            for row in reader:
                cid = (row.get("case_id") or "").strip()
                if verdict.get(cid) not in ("VIABLE", "FIX"):
                    bad.append(f"{cid}: verdict {verdict.get(cid)}")
                if not (row.get("source_path") or "").strip():
                    bad.append(f"{cid}: source_path blank")
                if (row.get("source_trust") or "").strip() not in TRUST:
                    bad.append(f"{cid}: source_trust")
                if not (row.get("rulings") or "").strip():
                    bad.append(f"{cid}: rulings blank")
    print(f"csv bad {len(bad)}" + (f" {bad[:5]}" if bad else ""))
    return 0 if not (missing or dup or extra or bad) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
