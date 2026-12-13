"""F-D3-13 recheck (T-AUD-667): CLAUDE.md's pack-routing table and ROADMAP reported done work as pending/blocked,
and the roster said two coders.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-13.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("old roster", "CLAUDE.md", r"Coders are two omp agents"),
    ("T-WIRE-1 blocked", "CLAUDE.md", r"T-WIRE-1` blocked until"),
    ("T-VLIVE-1 runnable", "CLAUDE.md", r"pilot `T-VLIVE-1` runnable now"),
    ("T-V7-1 pending", "CLAUDE.md", r"only `T-V7-1` .*is `pending`"),
    ("T-SHIP pending", "CLAUDE.md", r"T-SHIP-1/3/4/UI-1 `pending`"),
    ("ROADMAP T-GV2-2", "ROADMAP.md", r"T-GV2-2 deferred to Stage 4"),
    ("new roster", "CLAUDE.md", r"identities in `\.agent/coders/`"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
