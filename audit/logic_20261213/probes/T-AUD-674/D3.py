"""Probe D3 (T-AUD-674): Unbounded pid_oxygen_sensor_volts clamped to valid lambda, flipping verdict."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    for rel in (
        "labs/obdlab",
        "labs/comlab",
        "labs/gaslab",
        "labs/dtclab",
        "labs/vinlab",
        "labs/dnalab",
        "labs/symptomlab",
        "apps/wired",
        "apps/ui",
    ):
        p = str(ROOT / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    from obdlab import SensorSignalTranslator
    from obdlab.core.exceptions import PIDValidationError
    from ui_payload import build_diagnose_payload
    from wired.composition import diagnose

    base = {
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
    res_ok = diagnose(build_diagnose_payload(base))

    bad_afr = build_diagnose_payload(dict(base, obd_upstream_o2_val=14.7))
    bad_neg = build_diagnose_payload(dict(base, obd_upstream_o2_val=-50.0))

    try:
        obd_afr = SensorSignalTranslator().translate(bad_afr["obd"])
        obd_neg = SensorSignalTranslator().translate(bad_neg["obd"])
        res_afr = diagnose(bad_afr)
    except PIDValidationError:
        print("NOREPRO D3")
        return 1

    if (
        obd_afr.normalized_obd_lambda == 0.95
        and obd_neg.normalized_obd_lambda == 1.05
        and res_ok.diagnostic_verdict.fault_code == "NF-001"
        and res_afr.diagnostic_verdict.fault_code != res_ok.diagnostic_verdict.fault_code
    ):
        print(
            "REPRO D3 "
            f"volts=14.7->lambda={obd_afr.normalized_obd_lambda},verdict={res_afr.diagnostic_verdict.fault_code} "
            f"(volts=-50.0->lambda={obd_neg.normalized_obd_lambda}) "
            "vs PIDValidationError outside physical narrowband range"
        )
        return 0
    print("NOREPRO D3")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
