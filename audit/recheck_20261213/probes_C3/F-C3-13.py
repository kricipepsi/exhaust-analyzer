"""T-AUD-663 recheck of F-C3-13: re-runs the R1 report's probe `test_f13_fluid_misfire_tag_from_dtc_plus_cl_only` (audit/scratch/C3/test_c3_probes.py).

Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-13.py
A failing assertion means the defect reproduces; the printed rows are the evidence.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
try:
    P.test_f13_fluid_misfire_tag_from_dtc_plus_cl_only()
    print("F-C3-13: report probe PASSED (defect not reproduced)")
except AssertionError as e:
    print("F-C3-13: report probe FAILED (defect reproduces):")
    print(str(e).split("\nassert ")[0])
