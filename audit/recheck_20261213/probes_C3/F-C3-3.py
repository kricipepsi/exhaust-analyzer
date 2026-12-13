"""T-AUD-663 recheck of F-C3-3: an absent drive-cycle count must not read as CODES_RECENTLY_CLEARED, and the
producer census of the gate inputs under apps/ (the finding's second clause).

Re-runs the R1 report's probe `test_f3_trim_gate_constant_for_ui_payloads` and prints the decisive values.
Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-3.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
C = P._composition()
gates = [C._run_obdlab(dict(P.UI_OBD_WARM, coolant_temp_c=ect), C._build_fallback_vin_dna(P.VIN_HIGH))
         .trim_analytics_gate.value for ect in (80.0, 90.0, 100.0)]
print(f"UI-shaped warm closed-loop payloads (no drive_cycles_since_clear) -> {gates}")
census = {}
for k in ("drive_cycles_since_clear", "active_dtcs", "throttle_pos", "dfco_active"):
    pat = re.compile(rf"[\"']{k}[\"']")
    census[k] = sorted(str(f.relative_to(ROOT)).replace("\\", "/") for f in (ROOT / "apps").rglob("*.py")
                       if "tests" not in f.parts and pat.search(f.read_text(encoding="utf-8", errors="replace")))
print(f"non-test producers under apps/: {census}")
try:
    P.test_f3_trim_gate_constant_for_ui_payloads()
    print("F-C3-3: report probe PASSED (gate is not constant for UI payloads)")
except AssertionError as e:
    print("F-C3-3: report probe FAILED (defect reproduces):")
    print(str(e).split("\nassert ")[0])
