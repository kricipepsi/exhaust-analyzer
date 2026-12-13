"""F-D2-25 recheck (T-AUD-666, 2026-12-13): re-runs the report's KR1/KR2 enforcement and trace checks.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-25.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

total = 0
for k in ("KR1", "KR2", "KR3", "KR4"):
    n = sum((ROOT / f"labs/gaslab/docs/{d}_GASLab.md").read_text(encoding="utf-8").count(k) for d in ("HLD", "DLD", "LLD", "BDD"))
    total += n
    print(k, "hits in HLD/DLD/LLD/BDD:", n)
iso = [p.relative_to(ROOT).as_posix() for p in (ROOT / "labs/gaslab/tests").rglob("*.py")
       if "isolation" in p.read_text(encoding="utf-8", errors="replace").lower()]
print("gaslab isolation tests:", iso)
for rel in ("labs/gaslab/tests/generative/test_fuzz.py", "labs/gaslab/tests/generative/test_boundary.py"):
    if not (ROOT / rel).exists():  # test_fuzz.py retired by T-AUD-734 (Cowork probe repair, 2026-12-13)
        print(f"{rel}: absent")
        continue
    for i, ln in enumerate((ROOT / rel).read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"pytest\.mark\.skip|^\s+assert ", ln):
            print(f"{rel}:{i}: {ln.strip()[:140]}")
print("RESULT:", "defect reproduces: no 95 % assertion, no isolation test, no KR traced past the PRD"
      if total == 0 and not iso else "defect changed: re-read")
