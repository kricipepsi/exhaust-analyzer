"""F-C5-10 recheck: no form input is collected and then never sent.

The October AppTest probe (test_f10_inputs_never_sent) drives widgets that no longer exist and
dies on a missing raw_payload; this probe checks the six inputs by label and key in app.py, then
runs the two fix-row tests that pin the change.
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
src = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8")
for label in ("Fuel blend", "fuel_blend", "Mileage", "mileage__", "Free-text notes", "OBDLab (High Idle)\"",
              "obd_rpm_high", "Result state", "mon_state_"):
    print(f"{label!r} in app.py: {label in src}")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
out = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                      "tests/test_t_aud_4r_inputs_reach_a_reader.py", "tests/test_t_aud_4n_no_dead_inputs.py"],
                     cwd=ROOT / "apps/ui", capture_output=True, text=True, env=env, timeout=280)
print("apps/ui fix-row tests:", out.stdout.strip().splitlines()[-1])
