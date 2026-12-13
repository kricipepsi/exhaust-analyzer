"""F-D2-2 recheck (T-AUD-666, 2026-12-13): re-runs the report probe test_d2_inbound_contract_shape_per_hld.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-2.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

sys.modules.setdefault("comlab.projection", types.SimpleNamespace(project=None))  # pyright: ignore[reportArgumentType]  # deleted by 0e0f2095; unused here
spec = importlib.util.spec_from_file_location("d2", ROOT / "audit/scratch/D2/test_d2_probes.py")
if spec is None or spec.loader is None:
    raise ImportError("report probe module not found under audit/scratch/D2")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    mod.test_d2_inbound_contract_shape_per_hld()
    ok = True
except AssertionError:
    ok = False
print("RESULT:", "defect gone (a vehicle_dna top-level request is accepted)" if ok else "defect reproduces")
