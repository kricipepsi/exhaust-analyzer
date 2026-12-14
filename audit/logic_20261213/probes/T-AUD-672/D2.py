"""Probe D2 (T-AUD-672): C2 defaults absent catalyst_index_ratio (None) to 0.0 and prunes CF-001."""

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
        "dtc_module": True,
        "gas_hc": 120,
        "gas_co": 0.4,
        "gas_co2": 13.5,
        "gas_o2": 0.8,
        "gas_nox": 450,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
        "dtc_confirmed": "P0420",
        "dtc_active_mil": True,
        "ff_calculated_load_pct": 20.0,
        "ff_engine_rpm": 850,
        "ff_coolant_temp_c": 90.0,
        "ff_short_term_ft1": 0.0,
        "ff_long_term_ft1": 0.0,
        "ff_manifold_pressure_kpa": 32.0,
        "ff_vehicle_speed_kmh": 0,
        "ff_ignition_advance_deg": 12.0,
        "ff_intake_air_temp_c": 25.0,
        "ff_maf_gps": 2.5,
        "ff_throttle_pos_pct": 5.0,
        "ff_fuel_system_status": "CL",
    }
    without_c2 = diagnose(build_diagnose_payload(base)).diagnostic_verdict
    with_stft_only = diagnose(build_diagnose_payload({**base, "stft_idle_pct": 0.0})).diagnostic_verdict
    if without_c2.fault_code == "CF-001" and with_stft_only.fault_code != "CF-001":
        print(
            f"REPRO D2 with_stft_idle_only={with_stft_only.fault_code}({with_stft_only.confidence_score:.2f}) "
            f"vs expected={without_c2.fault_code}({without_c2.confidence_score:.2f}) when catalyst_index_ratio is None"
        )
        return 0
    print("NOREPRO D2")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
