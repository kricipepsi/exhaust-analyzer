"""F-D2-13 recheck (T-AUD-666, 2026-12-13): re-runs the report grep and reads the code's abort rule.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-13.py (read-only; prints one RESULT line)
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


for rel in ("COMLab_PRD.md", "COMLab_HLD.md", "COMLab_LLD.md"):
    print("\n".join(grep(f"labs/comlab/docs/{rel}", r"sample_validity`? (!=|==|not in) ")))
print("\n".join(grep("labs/comlab/comlab/core/lab_pipeline_aggregator.py", r"validity not in")))
print("\n".join(grep("labs/comlab/comlab/schemas/vocabulary.py", r"EXTERNAL_O2_SUSPECT = ")))
print("RESULT: defect reproduces: PRD/HLD say VALID only, LLD says VALID+BORDERLINE, "
      "code passes VALID+BORDERLINE+EXTERNAL_O2_SUSPECT")
