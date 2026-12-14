"""Probe D11 (T-AUD-672): C6 _sensor_dynamics_state ignores raw maf_gps_*/calc_airflow_gps_* when delta_pct absent."""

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
    base = {
        "vin": "WVWZZZ1KZ6W123456",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "gas_hc": 30,
        "gas_co": 0.1,
        "gas_co2": 15.0,
        "gas_o2": 0.3,
        "gas_nox": 25,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
        "maf_gps_idle": 2.0,
        "calc_airflow_gps_idle": 4.0,
        "maf_gps_2500": 6.0,
        "calc_airflow_gps_2500": 12.0,
    }
    raw_only = diagnose(build_diagnose_payload(base)).diagnostic_verdict
    with_delta = diagnose(
        build_diagnose_payload(
            {**base, "maf_actual_calc_delta_pct_idle": -50.0, "maf_actual_calc_delta_pct_2500": -50.0}
        )
    ).diagnostic_verdict
    if raw_only.fault_family == "no_fault" and with_delta.fault_family == "sensor_fault":
        print(
            f"REPRO D11 raw_maf_calc_only={raw_only.fault_code}({raw_only.fault_family}) "
            f"vs with_delta_pct={with_delta.fault_code}({with_delta.fault_family})"
        )
        return 0
    print("NOREPRO D11")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
