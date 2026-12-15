"""T-AUD-663 recheck of F-C3-8: an out-of-range wideband lambda is clamped without a flag (NO_FAULT), and the
O2_CHANNEL_FAULT mode is not on the payload.

New probe: the report's `test_f8_wideband_clamp_unflagged` now stops at ratio=inf with PIDValidationError (non-finite
input is rejected since T-AUD-107); this probe drops inf and keeps the report's other ratios.
Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-8.py
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
wb = P.dna(upstream_o2_type=P.O2SensorType.WIDEBAND_LINEAR)
res = {}
for r in (0.5, 0.69, 0.70, 1.30, 1.31, 1.6, math.inf):
    try:
        p = P.tr(d=wb, pid_wideband_equivalence_ratio=r)
        res[r] = p.o2_failure_mode.value
        print(f"wideband ratio {r} -> normalized_obd_lambda={p.normalized_obd_lambda} o2_failure_mode={res[r]}")
    except Exception as e:  # noqa: BLE001
        print(f"wideband ratio {r} -> {type(e).__name__}: {e}")
print(f"'o2_normalization_mode' in OBDLivePayload fields: {'o2_normalization_mode' in type(P.tr()).model_fields}")
hit = res.get(1.31) == "NO_FAULT" or res.get(0.5) == "NO_FAULT"
print("F-C3-8: defect reproduces (clamped lambda reported NO_FAULT)" if hit else "F-C3-8: defect not reproduced")
