"""Probe D1 (T-AUD-676): an out-of-range gas value raises from diagnose() instead of an S3 abort (Lead L1)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    for rel in ("apps/wired", "apps/ui"):
        p = str(ROOT / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    from ui_payload import build_diagnose_payload
    from wired import diagnose

    widgets = {
        "vin": "",
        "gas_module": True,
        "obd_module": True,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "gas_hc": 25000,  # past GASLab's and GasLabPayload's 0..20000 ppm bound (charter B4)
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
    try:
        result = diagnose(raw)
    except Exception as exc:  # noqa: BLE001 - the raw exception is the defect
        print(f"REPRO D1 diagnose raised {type(exc).__name__} ({str(exc).splitlines()[0]}) "
              "vs FATAL_INCOMPLETE abort from the S3 gate (CHARTER B3)")
        return 0
    print(f"NOREPRO D1 degradation_mode={result.execution_meta.degradation_mode}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
