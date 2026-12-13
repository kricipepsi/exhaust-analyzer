"""T-AUD-663 recheck of F-C3-1: a cold (frozen) OBDLab run must emit no made-up lambda 1.0.

Re-runs the R1 report's probe `test_f1_cold_engine_lambda_sentinel_decides_verdict` and prints the decisive values.
Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-1.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
C = P._composition()
obd = {"coolant_temp_c": 40.0, "shrtft1": 0.0, "longft1": 0.0, "engine_rpm": 800, "number_of_banks": 1,
       "shrtft2": None, "longft2": None, "fuel_sys_status": "OL"}
for volts in (0.85, 0.15):
    o = dict(obd, pid_oxygen_sensor_volts=volts)
    lab = C._run_obdlab(o, C._build_fallback_vin_dna(P.VIN_HIGH))
    r = C.diagnose({"vin": P.VIN_HIGH, "triage": P.TRIAGE,
                    "gas": dict(P.GAS_RICH, engine_state="STABILIZED_IDLE"), "obd": o})
    print(f"ECT 40 volts={volts}: OBDLab lambda={lab.normalized_obd_lambda} warmed={lab.engine_warmed} "
          f"-> {P._verdict(r)}")
try:
    P.test_f1_cold_engine_lambda_sentinel_decides_verdict()
    print("F-C3-1: report probe PASSED (verdict equals the normalized_obd_lambda=None counterfactual)")
except AssertionError as e:
    print("F-C3-1: report probe FAILED (defect reproduces):")
    print(str(e).split("\nassert ")[0])
