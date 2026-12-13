"""R0-5 recheck (T-AUD-667): repo CLAUDE.md §Environment still describes the Linux Mint host, `/agent_workspace`
and `.venv-wired`, not the Windows tree the operator works on.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/R0-5.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("linux host heading", "CLAUDE.md", r"Linux Mint host"),
    ("workspace root", "CLAUDE.md", r"Workspace root is .*agent_workspace"),
    ("venv-wired", "CLAUDE.md", r"\.venv-wired"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:3]:
        print("   ", h)
