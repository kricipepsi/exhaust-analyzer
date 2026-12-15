"""Probe D2 (T-AUD-674): Absent fuel_sys_status silently fabricated as CL, flipping verdict."""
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
    from obdlab.schemas.vocabulary import FuelSystemStatus, TrimAnalyticsGate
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
        "obd_shrtft1": 18.0,
        "obd_longft1": 18.0,
        "obd_upstream_o2_val": 0.45,
        "obd_fuel_sys_status": "",
    }
    payload_blank = build_diagnose_payload(base)
    if "fuel_sys_status" in payload_blank["obd"]:
        print("NOREPRO D2")
        return 1

    obd_warm = SensorSignalTranslator().translate(payload_blank["obd"])
    cold = dict(base, obd_coolant_temp_c=40.0)
    obd_cold = SensorSignalTranslator().translate(build_diagnose_payload(cold)["obd"])

    res_blank = diagnose(payload_blank)
    res_ol = diagnose(build_diagnose_payload(dict(base, obd_fuel_sys_status="OL_FAULT")))

    if (
        obd_warm.fuel_system_status == FuelSystemStatus.CL
        and obd_warm.trim_analytics_gate == TrimAnalyticsGate.VALID
        and obd_cold.fuel_system_status == FuelSystemStatus.CL
        and res_blank.diagnostic_verdict.fault_code != res_ol.diagnostic_verdict.fault_code
    ):
        print(
            "REPRO D2 "
            f"absent->({obd_warm.fuel_system_status.value},{obd_warm.trim_analytics_gate.value},"
            f"cold={obd_cold.fuel_system_status.value},verdict={res_blank.diagnostic_verdict.fault_code}) "
            f"vs None/OPEN_LOOP (OL verdict={res_ol.diagnostic_verdict.fault_code})"
        )
        return 0
    print("NOREPRO D2")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
