"""F-D3-11 recheck (T-AUD-667): tracked symlinks apps/wired/{harness,_jaeger} point at /agent_workspace/ARCHIVE, and
the COMLab bootstrap names apps/wired/harness/ as the full-chain gate.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-11.py"""
from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
for link in ("apps/wired/harness", "apps/wired/_jaeger"):
    mode = subprocess.run(["git", "ls-files", "-s", link], cwd=ROOT, capture_output=True, text=True).stdout.split(" ")[0]
    target = subprocess.run(["git", "cat-file", "-p", f"HEAD:{link}"], cwd=ROOT, capture_output=True, text=True).stdout
    print(f"{link}: git mode {mode or 'untracked'} -> {target.strip()} resolves={(ROOT / link).exists()}")
rx = r"wired gate `apps/wired/harness/`"
p = ROOT / "labs/comlab/tasks/COMLAB_TASKS_START_HERE.md"
for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
    if re.search(rx, line):
        print(f"labs/comlab/tasks/COMLAB_TASKS_START_HERE.md:{n}: ...{re.search(r'.{40}' + rx, line).group(0)}")
