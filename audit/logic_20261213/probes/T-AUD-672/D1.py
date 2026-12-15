"""Probe D1 (T-AUD-672, Lead L1): C9 HealthConfirmationState ignores confirmed DTCs and active MIL."""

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
        "vin": "WDD1770441J098476",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": True,
        "gas_hc": 180,
        "gas_co": 0.3,
        "gas_co2": 13.5,
        "gas_o2": 0.6,
        "gas_nox": 45,
        "obd_engine_rpm": 850,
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
        "mode06_min_margin_pct": 91.8,
        "warmup_cycles_since_clear": 13,
        "km_since_clear": 1186,
        "stft_idle_pct": -1.5,
        "ltft_idle_pct": -6.0,
        "stft_2500_pct": 0.2,
        "ltft_2500_pct": -5.7,
        "dtc_confirmed": "P0507",
        "dtc_active_mil": True,
        "ff_calculated_load_pct": 15.0,
        "ff_engine_rpm": 850,
        "ff_coolant_temp_c": 90.0,
        "ff_short_term_ft1": 0.0,
        "ff_long_term_ft1": 0.0,
        "ff_manifold_pressure_kpa": 30.0,
        "ff_vehicle_speed_kmh": 0,
        "ff_ignition_advance_deg": 12.0,
        "ff_intake_air_temp_c": 25.0,
        "ff_maf_gps": 2.0,
        "ff_throttle_pos_pct": 5.0,
        "ff_fuel_system_status": "CL",
    }
    res = diagnose(build_diagnose_payload(widgets))
    verdict = res.diagnostic_verdict
    if verdict.fault_code == "NF-001" and not verdict.is_fault_detected:
        print(
            f"REPRO D1 fault_code={verdict.fault_code} confidence={verdict.confidence_score} "
            f"is_fault={verdict.is_fault_detected} vs not NF-001 (confirmed P0507 + active_mil=True)"
        )
        return 0
    print("NOREPRO D1")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
