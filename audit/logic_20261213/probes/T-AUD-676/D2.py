"""Probe D2 (T-AUD-676): a non-boolean C3/C9 OBD flag raises from diagnose() instead of an S3 abort (Lead L1)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    for rel in ("apps/wired", "apps/ui"):
        p = str(ROOT / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    from wired import diagnose

    raw = {
        "vin": "UNKNOWNVIN0000000",
        "gas": {"hc": 20, "co": 0.1, "co2": 14.8, "o2": 0.2, "nox": 50},
        "obd": {
            "engine_rpm": 800,
            "coolant_temp_c": 90.0,
            "shrtft1": 2.0,
            "longft1": 1.0,
            "pid_oxygen_sensor_volts": 0.45,
            "number_of_banks": 1,
            "bidirectional_fuel_response_ok_bool": "maybe",  # not a bool; no S3 check reads it
        },
    }
    try:
        result = diagnose(raw)
    except Exception as exc:  # noqa: BLE001 - the raw exception is the defect
        print(f"REPRO D2 diagnose raised {type(exc).__name__} "
              "vs OBD_INPUT_OUT_OF_RANGE / FATAL_INCOMPLETE abort from the S3 gate (CHARTER B3)")
        return 0
    print(f"NOREPRO D2 degradation_mode={result.execution_meta.degradation_mode}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
