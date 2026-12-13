"""T-AUD-663 recheck of F-C3-9: NaN and bool O2 inputs must be rejected, not turned into a definite lambda.

Re-runs the R1 report's probe `test_f9_nan_and_bool_o2_inputs` and prints the decisive values.
Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-9.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
wb = P.dna(upstream_o2_type=P.O2SensorType.WIDEBAND_LINEAR)
for label, kw in (("narrowband volts", "pid_oxygen_sensor_volts"), ("wideband ratio", "pid_wideband_equivalence_ratio")):
    for v in (float("nan"), True, False):
        try:
            p = P.tr(d=wb if kw.startswith("pid_wide") else None, **{kw: v})
            print(f"{label}={v!r} -> lambda={p.normalized_obd_lambda} {p.o2_failure_mode.value}")
        except Exception as e:  # noqa: BLE001
            print(f"{label}={v!r} -> {type(e).__name__}: {e}")
try:
    P.test_f9_nan_and_bool_o2_inputs()
    print("F-C3-9: report probe PASSED (NaN and bool rejected)")
except AssertionError as e:
    print("F-C3-9: report probe FAILED (defect reproduces):")
    print(str(e).split("\nassert ")[0])
