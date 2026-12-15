"""F-C4-4: registry pid o2_downstream must resolve to the measured downstream sensor, not FF o2_voltage_b1s1."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "labs/comlab"), str(ROOT / "apps/wired")]  # the apps/wired pytest pythonpath


import registry.integration_shim as shim  # noqa: E402

ff = {"o2_voltage_b1s1": 0.85, "coolant_temp_c": 90.0}
both = {"obd_live_data": {"downstream_o2_v": 0.10}, "dtc_lab_output": {"freeze_frame": ff}}
ff_only = {"dtc_lab_output": {"freeze_frame": ff}}
print("chain o2_downstream =", shim._PID_DISPATCH["o2_downstream"])
print("measured downstream_o2_v=0.10 + FF b1s1=0.85 -> o2_downstream =", shim._resolve_pid_from_payload(both, "o2_downstream"),
      "| FF b1s1=0.85 only ->", shim._resolve_pid_from_payload(ff_only, "o2_downstream"),
      "| control o2_voltage ->", shim._resolve_pid_from_payload(ff_only, "o2_voltage"))
