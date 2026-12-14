"""Probe D2 (T-AUD-677): the C9 whole-number counters are emitted as float, not int (Lead L2)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
COUNTERS = ("stored_dtc_count", "pending_dtc_count", "permanent_dtc_count", "warmup_cycles_since_clear",
            "miles_since_clear")


def main() -> int:
    sys.path.insert(0, str(ROOT / "apps/ui"))
    from ui_payload import build_diagnose_payload

    widgets = {
        "obd_module": True,
        "active_number_of_banks": 1,
        "stored_dtc_count": 3,
        "pending_dtc_count": 0,
        "permanent_dtc_count": 1,
        "warmup_cycles_since_clear": 13,
        "km_since_clear": 1186,  # 1186 km / 1.609344 = 736.94 -> 737 miles
    }
    obd = build_diagnose_payload(widgets)["obd"]
    observed = {k: type(obd[k]).__name__ for k in COUNTERS}
    if any(t != "int" for t in observed.values()):
        print(f"REPRO D2 {observed} (miles_since_clear={obd['miles_since_clear']!r}) "
              "vs every counter int (CHARTER B1)")
        return 0
    print(f"NOREPRO D2 {observed}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
