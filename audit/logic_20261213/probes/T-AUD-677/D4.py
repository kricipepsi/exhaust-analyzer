"""Probe D4 (T-AUD-677): the freeze-frame upstream O2 B1S1 voltage is gated on the downstream sensor."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    sys.path.insert(0, str(ROOT / "apps/ui"))
    from ui_payload import build_diagnose_payload

    widgets = {
        "dtc_module": True,
        "dtc_confirmed": "P0171",
        "active_upstream_o2_type": "NARROWBAND",
        "active_downstream_o2_present": False,  # upstream B1S1 fitted, no post-cat sensor
        "ff_add_extended": True,
        "ff_o2_voltage_b1s1": 0.45,
    }
    ff = build_diagnose_payload(widgets)["dtc"].get("raw_freeze_frame") or {}
    if "o2_voltage_b1s1" not in ff:
        print("REPRO D4 raw_freeze_frame has no o2_voltage_b1s1 when the downstream sensor is absent "
              "vs 0.45 kept: B1S1 is the upstream sensor (ui_payload.py:517 FIELD_HELP, :812-813 PID $13)")
        return 0
    print(f"NOREPRO D4 o2_voltage_b1s1={ff['o2_voltage_b1s1']}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
