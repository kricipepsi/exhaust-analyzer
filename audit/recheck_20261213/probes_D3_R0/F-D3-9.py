"""F-D3-9 recheck (T-AUD-667): post_cat_trim PCT-2..10 `pending` behind pending blockers; PCT-9/10 name apps/wiredV2.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-9.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("pending PCT rows", "planning/post_cat_trim/*.md", r"^\| PCT-\d+ \|.*\| pending \|"),
    ("deferred PCT rows", "planning/post_cat_trim/*.md", r"^\| PCT-\d+ \|.*\| deferred \|"),
    ("wiredV2 paths", "planning/post_cat_trim/*.md", r"apps/wiredV2/"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
print("apps/wiredV2 exists:", (ROOT / "apps/wiredV2").exists())
