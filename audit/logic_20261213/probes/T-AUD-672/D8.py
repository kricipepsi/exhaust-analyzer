"""Probe D8 (T-AUD-672): _FF_WARM_ECT_C=70.0 drifts from OBDLab ECT_WARM_THRESHOLD=75, leaking cold FF trims at 72 C."""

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
    def run_at_ect(ect_c: float):
        widgets = {
            "vin": "WVWZZZ1KZ6W123456",
            "gas_module": True,
            "obd_module": True,
            "dtc_module": True,
            "gas_hc": 40,
            "gas_co": 0.1,
            "gas_co2": 14.5,
            "gas_o2": 0.5,
            "gas_nox": 40,
            "obd_engine_rpm": 800,
            "obd_coolant_temp_c": ect_c,
            "obd_shrtft1": 25.0,
            "obd_longft1": 20.0,
            "obd_upstream_o2_val": 0.45,
            "active_upstream_o2_type": "NARROWBAND",
            "active_number_of_banks": 1,
            "obd_fuel_sys_status": "CL",
            "dtc_confirmed": "P0507",
            "dtc_active_mil": True,
            "ff_calculated_load_pct": 20.0,
            "ff_engine_rpm": 850,
            "ff_coolant_temp_c": ect_c,
            "ff_short_term_ft1": 25.0,
            "ff_long_term_ft1": 20.0,
            "ff_manifold_pressure_kpa": 32.0,
            "ff_vehicle_speed_kmh": 0,
            "ff_ignition_advance_deg": 12.0,
            "ff_intake_air_temp_c": 25.0,
            "ff_maf_gps": 2.5,
            "ff_throttle_pos_pct": 5.0,
            "ff_fuel_system_status": "CL",
        }
        return diagnose(build_diagnose_payload(widgets)).diagnostic_verdict

    v72 = run_at_ect(72.0)
    v69 = run_at_ect(69.0)
    if v72.fault_code == "LC-001" and v69.fault_code != "LC-001":
        print(
            f"REPRO D8 ect=72C_verdict={v72.fault_code}({v72.confidence_score:.2f}) "
            f"vs ect=69C_verdict={v69.fault_code} (cold FF trims leaked below 75 C)"
        )
        return 0
    print("NOREPRO D8")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
