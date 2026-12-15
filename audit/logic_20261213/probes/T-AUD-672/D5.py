"""Probe D5 (T-AUD-672): _lean_root_cause_state returns None when idle/2500 trims are absent, blocking WOT shortfall."""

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
        "gas_hc": 40,
        "gas_co": 0.1,
        "gas_co2": 14.8,
        "gas_o2": 0.4,
        "gas_nox": 30,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
        "wideband_lambda_wot": 1.18,
        "fuel_rail_pressure_load_kpa": 200.0,
        "fuel_rail_pressure_desired_load_kpa": 400.0,
    }
    without_idle = diagnose(build_diagnose_payload(base)).diagnostic_verdict
    with_zero_idle = diagnose(build_diagnose_payload({**base, "stft_idle_pct": 0.0})).diagnostic_verdict
    if without_idle.fault_family == "no_fault" and with_zero_idle.fault_family in {"lean_condition", "vacuum_leak"}:
        print(
            f"REPRO D5 without_idle_trims={without_idle.fault_code}({without_idle.fault_family}) "
            f"vs with_stft_idle_0={with_zero_idle.fault_code}({with_zero_idle.fault_family})"
        )
        return 0
    print("NOREPRO D5")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
