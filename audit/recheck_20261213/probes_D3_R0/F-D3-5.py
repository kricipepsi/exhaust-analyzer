"""F-D3-5 recheck (T-AUD-667): graph-build lane rules contradict each other, and the next `pending` graph task
(T-GR-10, Nemo) gives a coder a build subcommand; T-GR-11 was `pending` behind a pending blocker.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-5.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("AGENTS exception", "AGENTS.md", r"exception is the|T-GR-10/11"),
    ("START_HERE exception", "planning/graph_rollout/GRAPH_ROLLOUT_START_HERE.md", r"except `extract` in T-GR-10/11"),
    ("DECISIONS: all builds architect", "DECISIONS.md", r"Architect runs all graph BUILD tasks"),
    ("DECISIONS Q-GRAPH-LANES names T-GR-10/11", "DECISIONS.md", r"Q-GRAPH-LANES.*T-GR-1[01]"),
    ("T-GR-10 pending (Nemo)", "planning/graph_rollout/GRAPH_ROLLOUT_PROGRESS.md", r"T-GR-10 <!--NEMO LANE-->.*\| pending \|"),
    ("T-GR-11 status", "planning/graph_rollout/GRAPH_ROLLOUT_PROGRESS.md", r"^\| T-GR-11 .*\| (pending|blocked) \|"),
    ("old v3 build-new-index", "v3/CLAUDE.md", r"building a \*new\* index"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
