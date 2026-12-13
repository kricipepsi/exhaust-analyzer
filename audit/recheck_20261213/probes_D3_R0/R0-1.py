"""R0-1 recheck (T-AUD-667): committed Firecrawl key. Is the file untracked, is the key still in public history,
and does AGENTS.md still say to read it from the repo? Prints counts only, never the key.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/R0-1.py"""
from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [("doc now", "AGENTS.md", r"FIRECRAWL_API_KEY` is not in the repo")]
CMDS = [
    ("tracked files", "git ls-files _skills/firecrawl-web-scraping-search/"),
    ("key in HEAD tree (count only)", 'git grep -cE "fc-[A-Za-z0-9]{20,}" HEAD -- . || echo "0 files"'),
    ("key in 8463d217 (count only)", 'git grep -cE "fc-[A-Za-z0-9]{20,}" 8463d217 -- _skills'),
    ("8463d217 reachable from HEAD", "git merge-base --is-ancestor 8463d217 HEAD && echo yes || echo no"),
]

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
