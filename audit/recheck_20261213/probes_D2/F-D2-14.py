"""F-D2-14 recheck (T-AUD-666, 2026-12-13): runs a will_not_start session and reads the GAS_DOMINANT copy.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-14.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import importlib.util
import re
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator  # noqa: E402


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


sys.modules.setdefault("comlab.projection", types.SimpleNamespace(project=None))  # pyright: ignore[reportArgumentType]  # deleted by 0e0f2095; unused here
spec = importlib.util.spec_from_file_location("d2", ROOT / "audit/scratch/D2/test_d2_probes.py")
if spec is None or spec.loader is None:
    raise ImportError("report probe module not found under audit/scratch/D2")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)
out = LabPipelineAggregator().process(
    d2._req(symptom={"environmental_conditions": {"engine_state": "will_not_start", "occurs_during": "always"}}))
rd = out.execution_meta.lab_routing_directive
print("will_not_start -> degradation_mode:", out.execution_meta.degradation_mode,
      "| suppress_gaslab:", rd.suppress_gaslab if rd else None)
print("\n".join(grep("labs/comlab/docs/COMLab_PRD.md", r"diagnosis rests on the gas sample|`GAS_DOMINANT` mode")))
print("\n".join(grep("apps/ui/ui_payload.py", r"Gas analyser inputs skipped")))
gd = out.execution_meta.degradation_mode == "GAS_DOMINANT" and bool(rd and rd.suppress_gaslab)
print("RESULT:", "defect reproduces: a gas-suppressed non-starter is GAS_DOMINANT and the copy says it rests on the gas sample"
      if gd else "defect gone")
