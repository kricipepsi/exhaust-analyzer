"""F-D3-1 recheck (T-AUD-667): the git HARD RULE said never branch and work on main (main = production now).
Old sides from audit/scratch/D3/rules.py X1; new sides from T-AUD-7a.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-1.py"""
from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("old 4DLab", "4DLab_CLAUDE.md", r"Never create branches|proceed in the current\s+checkout"),
    ("old v3", "v3/CLAUDE.md", r"Never\s+branch, stash"),
    ("old git-not-initialised", "4DLab_CLAUDE.md", r"git is not yet initialized"),
    ("new 4DLab", "4DLab_CLAUDE.md", r"Never commit to, merge into"),
    ("new v3", "v3/CLAUDE.md", r"never commit to `main`"),
]
CMDS = [("docs that still say never branch (audit venue excluded)",
         "git grep -niE \"never (create )?branch\" -- *.md \":(exclude)audit\" \":(exclude)apps/wired/audit_tasks\"")]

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
