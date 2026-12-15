"""F-D3-8 recheck (T-AUD-667): Firecrawl auth documented as exported automatically, but the key file is untracked.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-8.py"""
from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("old AGENTS", "AGENTS.md", r"exported automatically by every"),
    ("old graph pack", "planning/graph_rollout/GRAPH_ROLLOUT_START_HERE.md", r"auth auto-exported"),
    ("new AGENTS", "AGENTS.md", r"is not in the repo"),
]
CMDS = [("API.md tracked (lines)", "git ls-files _skills/firecrawl-web-scraping-search/API.md | wc -l")]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
for label, cmd in CMDS:
    r = subprocess.run(cmd, cwd=ROOT, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"[{label}] $ {cmd}  (exit {r.returncode})")
    for line in (r.stdout + r.stderr).strip().splitlines()[-8:]:
        print("   ", line)
