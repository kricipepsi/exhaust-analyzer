"""T-AUD-663 recheck of F-C3-15: the SEMANTIC_ERROR gate value can never be emitted.

New probe: the report's `test_f15_semantic_error_unreachable` now stops at shrtft1=127 with PIDValidationError (the
trim bound is now [-100, 99.22]); this probe uses the in-bounds edge 99.22 and keeps the report's other cases.
Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-15.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
src = (ROOT / "labs/obdlab/obdlab/core/semantic_consistency_checker.py").read_text(encoding="utf-8")
appended = re.findall(r'gates_passed\.append\("([^"]+)"\)', src)
tsrc = (ROOT / "labs/obdlab/obdlab/core/sensor_signal_translator.py").read_text(encoding="utf-8")
call = re.search(r"semantic_gates_passed=\(([^)]*)\)", tsrc).group(1)
outcomes = {}
for upd in ({}, {"coolant_temp_c": 76.0, "fuel_sys_status": "OL"}, {"vss": 50.0, "engine_rpm": 500},
            {"fuel_sys_status": "OL_DRIVE"}, {"shrtft1": 99.22}, {"shrtft1": -100.0}):
    try:
        outcomes[str(upd)] = P.tr(**upd).trim_analytics_gate.value
    except Exception as e:  # noqa: BLE001
        outcomes[str(upd)] = type(e).__name__
print(f"gates appended: {appended}; translator passes ({call}); outcomes: {outcomes}")
hit = "SEMANTIC_ERROR" not in outcomes.values()
print("F-C3-15: defect reproduces (SEMANTIC_ERROR never emitted)" if hit else "F-C3-15: defect not reproduced")
