"""T-AUD-663 recheck of F-C3-16: re-runs the R1 report's probe `test_f16_unit_conversion_unguarded` (audit/scratch/C3/test_c3_probes.py).

Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-16.py
A failing assertion means the defect reproduces; the printed rows are the evidence.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
try:
    P.test_f16_unit_conversion_unguarded()
    print("F-C3-16: report probe PASSED (defect not reproduced)")
except AssertionError as e:
    print("F-C3-16: report probe FAILED (defect reproduces):")
    print(str(e).split("\nassert ")[0])
# Baseline for the None row: the same payload with no coolant field at all (not the alternate-unit path).
try:
    P.tr(drop=("coolant_temp_c",))
    print("no coolant field at all -> accepted")
except Exception as e:  # noqa: BLE001
    print(f"no coolant field at all -> {type(e).__name__}: {e}")
