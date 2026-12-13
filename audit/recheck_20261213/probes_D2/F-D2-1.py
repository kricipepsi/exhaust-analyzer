"""F-D2-1 recheck (T-AUD-666, 2026-12-13): re-runs the report probe test_d2_bias_direction_obd_lean_is_biased_low.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-1.py (read-only; prints one RESULT line)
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


def report_module(name: str):
    """Load the report's probe module unchanged; comlab.projection was deleted by 0e0f2095 (T-AUD-4q)."""
    sys.modules.setdefault("comlab.projection", types.SimpleNamespace(project=None))  # pyright: ignore[reportArgumentType]
    spec = importlib.util.spec_from_file_location(name, ROOT / "audit/scratch/D2" / f"{name}.py")
    if spec is None or spec.loader is None:
        raise ImportError("report probe module not found under audit/scratch/D2")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


try:
    report_module("test_d2_probes").test_d2_bias_direction_obd_lean_is_biased_low()
    ok = True
except AssertionError:
    ok = False
print("\n".join(grep("labs/comlab/comlab/core/perception_contradiction.py", r"bias_verdict=ChemicalSignature")))
print("RESULT:", "defect gone (OBD lean -> O2_SENSOR_BIASED_LOW)" if ok else "defect reproduces")
