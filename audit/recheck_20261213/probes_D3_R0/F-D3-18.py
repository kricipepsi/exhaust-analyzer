"""F-D3-18 recheck (T-AUD-667): "Never edit Vault/" vs the Vault pack bootstraps (listed as session bootstraps in
4DLab_CLAUDE.md) whose procedure flips their own ledger rows under Vault/.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-18.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("AGENTS rule", "AGENTS.md", r"Never edit `Vault/`"),
    ("bootstrap rows", "4DLab_CLAUDE.md", r"Vault pipeline pack"),
    ("bootstrap still routes to a Vault pack", "4DLab_CLAUDE.md", r"Vault/tasks/\w+_START_HERE\.md` \|"),
    ("pack procedure", "Vault/tasks/GAS_VAULT_TASKS_START_HERE.md", r"flip the ledger row to `done`"),
    ("Vault pending rows", "Vault/tasks/*_START_HERE.md", r"\| \**pending\** \|"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
