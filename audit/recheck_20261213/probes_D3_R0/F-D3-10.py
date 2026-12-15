"""F-D3-10 recheck (T-AUD-667): the documented one-time venv recipe installs `-e apps/wiredV2`, which does not exist.
The original probe (audit/scratch/D3/recipe_probe.sh) needs `uv`, which this host lacks; this probe checks the path.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-10.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("recipe", "4DLab_CLAUDE.md", r"-e apps/wiredV2"),
    ("bootstrap row", "4DLab_CLAUDE.md", r"apps/wiredV2/WIREDV2_START_HERE"),
    ("vault-live", "apps/vault/VAULT_LIVE_PROGRESS.md", r"apps/wiredV2"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
print("apps/wiredV2 exists:", (ROOT / "apps/wiredV2").exists())
print("apps/wired/pyproject.toml exists:", (ROOT / "apps/wired/pyproject.toml").exists())
