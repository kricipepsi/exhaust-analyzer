"""Probe D5 (T-AUD-677): the C4 downstream_o2_v passthrough bypasses the downstream-sensor gate and overwrites
the gated basic reading."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    sys.path.insert(0, str(ROOT / "apps/ui"))
    from ui_payload import build_diagnose_payload

    base = {"obd_module": True, "active_number_of_banks": 1, "obd_shrtft1": 1.0}
    no_sensor = build_diagnose_payload({**base, "active_downstream_o2_present": False, "downstream_o2_v": 0.70})
    both = build_diagnose_payload({**base, "active_downstream_o2_present": True, "obd_downstream_o2_v": 0.20,
                                   "downstream_o2_v": 0.70})
    gated = no_sensor["obd"].get("downstream_o2_v")
    kept = both["obd"].get("downstream_o2_v")
    if gated is not None or kept != 0.20:
        print(f"REPRO D5 downstream_o2_v={gated} with no downstream sensor and {kept} when both widgets are typed "
              "vs absent and 0.2 (the gate at ui_payload.py:1205 sends it only with a downstream sensor)")
        return 0
    print("NOREPRO D5")
    return 1


if __name__ == "__main__":
    sys.exit(main())
