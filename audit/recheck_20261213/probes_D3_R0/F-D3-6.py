"""F-D3-6 recheck (T-AUD-667): ROADMAP said the consumer must already exist; AGENTS rule 4 says it may be added in
the same change.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-6.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("old ROADMAP", "ROADMAP.md", r"existing consumer in COMLab|No consumer → it\s*doesn't ship"),
    ("new ROADMAP", "ROADMAP.md", r"The consumer may be one"),
    ("AGENTS rule 4", "AGENTS.md", r"may be one you add in the same change"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
