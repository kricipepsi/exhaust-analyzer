"""Probe D9 (T-AUD-672): C2-C9 workshop trim channels bypass _GATED_LIVE_TRIMS under ENGINE_COLD and open loop."""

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
        "obd_module": True,
        "dtc_module": False,
        "gas_hc": 40,
        "gas_co": 0.1,
        "gas_co2": 14.5,
        "gas_o2": 0.5,
        "gas_nox": 40,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 50.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "OL",
        "stft_idle_pct": -18.0,
        "ltft_idle_pct": 0.0,
    }
    verdict = diagnose(build_diagnose_payload(widgets)).diagnostic_verdict
    if verdict.fault_code == "RM-001" and verdict.fault_family == "rich_mixture":
        print(
            f"REPRO D9 cold_OL_verdict={verdict.fault_code}({verdict.confidence_score:.2f}) "
            f"vs gated/suppressed workshop trims under ECT=50 C and OL"
        )
        return 0
    print("NOREPRO D9")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
