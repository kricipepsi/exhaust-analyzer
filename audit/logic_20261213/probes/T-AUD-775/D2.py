"""Probe D2 (T-AUD-775): EF-004 says the ECU internal DTC alone gates it, but P0606 is DEFINITIVE, so it wins with no DTC."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from ui_payload import build_diagnose_payload  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    widgets = {
        "vin": "WVWZZZ1KZ6W123456",
        "gas_module": True,
        "obd_module": False,
        "dtc_module": False,
        "gas_hc": 50,
        "gas_co": 0.2,
        "gas_co2": 14.2,
        "gas_o2": 0.2,
        "gas_nox": 20,
    }
    v = diagnose(build_diagnose_payload(widgets)).diagnostic_verdict
    if v.fault_code == "EF-004" and not v.abstained:
        print(
            f"REPRO D2 no DTC, TIMING_RETARDED gas -> {v.fault_code}({v.fault_family}) {v.confidence_score} "
            "vs EF-004 not firing without P0606 (rules/ecu_fault.json EF-004 description)"
        )
        return 0
    print("NOREPRO D2")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
