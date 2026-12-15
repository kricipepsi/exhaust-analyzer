"""Probe D7 (T-AUD-776): with heater code P0053 and 0.1 V, SF-009 (stuck lean) outranks the heater rule SF-007."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]
logging.disable(logging.CRITICAL)

from ui_payload import build_diagnose_payload  # noqa: E402
from wired.composition import diagnose  # noqa: E402

# era3_014 UI widgets (T-AUD-672 D1) without the C9 counters, so the C9 health path stays out of play.
BASE = {
    "vin": "WDD1770441J098476", "gas_module": True, "obd_module": True, "dtc_module": True,
    "gas_hc": 180, "gas_co": 0.3, "gas_co2": 13.5, "gas_o2": 0.6, "gas_nox": 45,
    "obd_engine_rpm": 850, "obd_coolant_temp_c": 90.0, "obd_shrtft1": 0.0, "obd_longft1": 0.0,
    "obd_upstream_o2_val": 0.45, "active_upstream_o2_type": "NARROWBAND", "active_number_of_banks": 1,
    "obd_fuel_sys_status": "CL", "dtc_confirmed": "P0507", "dtc_active_mil": True,
    "ff_calculated_load_pct": 15.0, "ff_engine_rpm": 850, "ff_coolant_temp_c": 90.0, "ff_short_term_ft1": 0.0,
    "ff_long_term_ft1": 0.0, "ff_manifold_pressure_kpa": 30.0, "ff_vehicle_speed_kmh": 0,
    "ff_ignition_advance_deg": 12.0, "ff_intake_air_temp_c": 25.0, "ff_maf_gps": 2.0, "ff_throttle_pos_pct": 5.0,
    "ff_fuel_system_status": "CL",
}
CLEAN_GAS = {"gas_hc": 20, "gas_co": 0.1, "gas_co2": 15.0, "gas_o2": 0.2}


def verdict(**over):
    w = {k: v for k, v in {**BASE, **over}.items() if v is not None}
    return diagnose(build_diagnose_payload(w)).diagnostic_verdict


def siblings(v) -> dict[str, float]:
    return {s.fault_id: s.confidence_score for s in (v.differential_siblings or [])}


def main() -> int:
    v = verdict(ff_add_extended=True, active_downstream_o2_present=True, ff_o2_voltage_b1s1=0.1,
                dtc_confirmed="P0053")
    sib = siblings(v)
    if sib.get("SF-009", 0.0) > sib.get("SF-007", 1.0):
        print(f"REPRO D7 P0053 + o2 0.1 V -> SF-009 {sib['SF-009']} > SF-007 {sib['SF-007']} "
              "vs SF-007 leads sensor_fault (SF-007: P0053 heater DTC; SF-009: circuit DTC P0131/P0134)")
        return 0
    print("NOREPRO D7")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
