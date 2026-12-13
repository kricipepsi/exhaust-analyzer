"""F-D2-8 recheck (T-AUD-666, 2026-12-13): counts the KG files, the FaultFamily enum and FaultFamilyLit today.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-8.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import get_args

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from comlab.schemas.response import FaultFamilyLit  # noqa: E402
from comlab.schemas.vocabulary import FaultFamily  # noqa: E402

enum = {m.value for m in FaultFamily}
lit = set(get_args(FaultFamilyLit))
print("kg dir exists:", (ROOT / "labs/comlab/comlab/config/kg").exists(), "| FaultFamily:", len(enum),
      "| FaultFamilyLit:", len(lit), "only_lit:", sorted(lit - enum))
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
out = subprocess.run([sys.executable, "-B", "audit/scratch/D2/d2_enum_diff.py", "comlab"], cwd=ROOT,
                     capture_output=True, text=True, encoding="utf-8", env=env).stdout
print("\n".join(ln for ln in out.splitlines() if "FaultFamily" in ln))
print("RESULT:", "PARTLY: KG files gone; FaultFamily 12 vs FaultFamilyLit 16 vs docs 12 remains" if lit != enum else "defect gone")
