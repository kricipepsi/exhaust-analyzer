"""Probe D1 (T-AUD-674): SensorSignalTranslator fabricates defaults for absent PIDs (Lead L1)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    for rel in ("labs/obdlab", "apps/ui"):
        p = str(ROOT / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    from obdlab import SensorSignalTranslator
    from ui_payload import build_diagnose_payload

    widgets = {
        "vin": "",
        "gas_module": True,
        "obd_module": True,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "gas_hc": 20,
        "gas_co": 0.1,
        "gas_co2": 14.8,
        "gas_o2": 0.2,
        "gas_nox": 50,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 2.0,
        "obd_longft1": 1.0,
        "obd_upstream_o2_val": 0.45,
        "obd_fuel_sys_status": "CL",
    }
    raw = build_diagnose_payload(widgets)
    obd_in = raw["obd"]
    absent_keys = (
        "control_module_voltage_v",
        "calculated_engine_load_pct",
        "intake_air_temp_c",
        "throttle_pos_pct",
    )
    if any(k in obd_in for k in absent_keys):
        print("NOREPRO D1")
        return 1

    out = SensorSignalTranslator().translate(obd_in)
    if (
        out.control_module_voltage_v == 14.0
        and out.calculated_engine_load_pct == 0.0
        and out.intake_air_temp_c == 25.0
        and out.throttle_pos_pct == 0.0
    ):
        print(
            "REPRO D1 "
            f"vpwr={out.control_module_voltage_v},load={out.calculated_engine_load_pct},"
            f"iat={out.intake_air_temp_c},tps={out.throttle_pos_pct} "
            "vs None for unmeasured PIDs (CHARTER B5)"
        )
        return 0
    print("NOREPRO D1")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
