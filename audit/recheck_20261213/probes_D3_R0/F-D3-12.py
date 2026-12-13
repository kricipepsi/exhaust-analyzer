"""F-D3-12 recheck (T-AUD-667): coder launchers hard-code WS=/agent_workspace, so a fresh clone starts a coder with
no identity, no venv and no cwd. Re-runs the read-only audit probe audit/scratch/D3/launcher_probe.sh (omp stubbed).
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-12.py"""
from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
hard = [p.name for p in sorted(ROOT.glob("run-*.sh"))
        if re.search(r"^WS=/agent_workspace", p.read_text(encoding="utf-8"), re.M)]
print(f"run-*.sh with WS=/agent_workspace: {len(hard)} of {len(list(ROOT.glob('run-*.sh')))}: {hard}")
# On Windows a bare "bash" resolves to the WSL stub in System32; use Git Bash when it is installed.
git_bash = pathlib.Path("C:/Program Files/Git/usr/bin/bash.exe")
bash = str(git_bash) if git_bash.exists() else "bash"
r = subprocess.run([bash, "audit/scratch/D3/launcher_probe.sh"], cwd=ROOT, capture_output=True, text=True,
                   encoding="utf-8", errors="replace", timeout=60)
print((r.stdout + r.stderr).strip())
