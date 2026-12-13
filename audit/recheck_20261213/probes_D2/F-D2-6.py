"""F-D2-6 recheck (T-AUD-666, 2026-12-13): re-runs test_d2_outbound_has_schema_version; do the docs now record the shipped contract?

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-6.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from comlab.schemas.response import OrchestratorFinalUIOutput  # noqa: E402


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


absent = "schema_version" not in OrchestratorFinalUIOutput.model_fields
print("OrchestratorFinalUIOutput fields:", list(OrchestratorFinalUIOutput.model_fields))
docs = (grep("labs/comlab/docs/COMLab_HLD.md", r"has no `schema_version` field")
        + grep("labs/comlab/docs/COMLab_LLD.md",
               r"OrchestratorFinalUIOutput.schema_version|abstain_reason|`DifferentialSiblingOut` \||guard_suppressed")
        + grep("labs/comlab/docs/COMLab_PRD.md", r"`schema_version`: not shipped"))
print("\n".join(docs))
print("RESULT: schema_version absent in code:", absent, "| docs record the absence and the 4 extra fields:", len(docs) >= 5)
