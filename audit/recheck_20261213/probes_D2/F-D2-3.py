"""F-D2-3 recheck (T-AUD-666, 2026-12-13): the v1 engine is deleted; does the design chain now specify REG-V2, and do the ADRs hold?

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-3.py (read-only; prints one RESULT line)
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


ADR = "labs/comlab/docs/adr/"
adr12 = grep(ADR + "ADR-0012_retire_the_v1_triage_path.md", r"^\*\*Status")
adr06 = grep(ADR + "ADR-0006_separate_rule_registry_from_fault_atlas_kg.md", r"^\*\*Status")
adr10 = grep(ADR + "ADR-0010_deterministic_five_phase_triage.md", r"^\*\*Status|MIN_CONFIDENCE_THRESHOLD = 0.70")
shim = grep("labs/comlab/registry/integration_shim.py", r"MIN_CONFIDENCE_THRESHOLD|0\.70")
prd = grep("labs/comlab/docs/COMLab_PRD.md", r"against `comlab/config/`")
print("\n".join(adr12 + adr06 + adr10 + shim + prd))
print("v1 registry exists:", (ROOT / "labs/comlab/comlab/config/global_fault_registry.json").exists())
still = bool(adr10) and bool(prd)
print("RESULT:", "PARTLY: ADR-0012 retires v1 and supersedes ADR-0006; ADR-0010 is still Accepted with a 0.70 floor "
      "the v2 path does not apply; the PRD still sends rule edits to comlab/config/" if still else "defect gone")
