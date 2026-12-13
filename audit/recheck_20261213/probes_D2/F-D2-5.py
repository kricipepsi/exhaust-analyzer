"""F-D2-5 recheck (T-AUD-666, 2026-12-13): do the KG, the v1 registry and the consistency test the finding names still exist?

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-5.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


paths = ("labs/comlab/comlab/config/kg", "labs/comlab/comlab/config/global_fault_registry.json",
         "labs/comlab/tests/e2e/test_kg_registry_consistency.py", "labs/comlab/comlab/core/fault_atlas_kg.py")
gone = [p for p in paths if not (ROOT / p).exists()]
for p in paths:
    print(p, "MISSING" if p in gone else "EXISTS")
print("\n".join(grep("labs/comlab/docs/COMLab_HLD.md", r"### 5\.5")))
print("\n".join(grep("labs/comlab/docs/COMLab_DLD.md", r"describe the retired v1 files|name the retired v1 registry")))
print("RESULT:", "OBSOLETE: KG, v1 registry and the test are deleted (ADR-0012); nothing replaces the pairing contract"
      if len(gone) == len(paths) else "defect still has a target")
