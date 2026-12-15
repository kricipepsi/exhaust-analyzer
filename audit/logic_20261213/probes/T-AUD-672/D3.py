"""Probe D3 (T-AUD-672): C9 SYSTEM_HEALTH_CONFIRMED omits c5_decisive and overrides FUEL_DELIVERY_SHORTFALL."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from ui_payload import READINESS_MONITORS, build_diagnose_payload  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    widgets = {
        "vin": "WVWZZZ1KZ6W123456",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "gas_hc": 80,
        "gas_co": 0.1,
        "gas_co2": 13.0,
        "gas_o2": 1.2,
        "gas_nox": 80,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
        **{k: "Complete" for k, _ in READINESS_MONITORS},
        "stored_dtc_count": 0,
        "pending_dtc_count": 0,
        "permanent_dtc_count": 0,
        "mode06_min_margin_pct": 80.0,
        "warmup_cycles_since_clear": 10,
        "km_since_clear": 500,
        "stft_idle_pct": 1.0,
        "ltft_idle_pct": 2.0,
        "stft_2500_pct": 0.0,
        "ltft_2500_pct": 2.0,
        "wideband_lambda_wot": 1.18,
        "fuel_rail_pressure_load_kpa": 200.0,
        "fuel_rail_pressure_desired_load_kpa": 400.0,
    }
    verdict = diagnose(build_diagnose_payload(widgets)).diagnostic_verdict
    if verdict.fault_code == "NF-001" and verdict.fault_family == "no_fault":
        print(
            f"REPRO D3 fault_code={verdict.fault_code}({verdict.fault_family}, {verdict.confidence_score}) "
            f"vs lean_condition/vacuum_leak (C5 FUEL_DELIVERY_SHORTFALL active)"
        )
        return 0
    print("NOREPRO D3")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
