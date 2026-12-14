"""Probe D13 (T-AUD-674): Missing engine_rpm raises KeyError and cold absent trims default to 0.0."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab import SensorSignalTranslator  # noqa: E402
from obdlab.core.exceptions import PIDValidationError  # noqa: E402


def main() -> int:
    translator = SensorSignalTranslator()

    # Case A: missing engine_rpm raises raw KeyError instead of PIDValidationError.
    got_key_error = False
    try:
        translator.translate(
            {
                "coolant_temp_c": 90.0,
                "shrtft1": 0.0,
                "longft1": 0.0,
                "pid_oxygen_sensor_volts": 0.45,
            }
        )
    except KeyError:
        got_key_error = True
    except PIDValidationError:
        pass

    # Case B: cold engine with absent shrtft1/longft1 silently defaults both to 0.0.
    cold_defaulted = False
    try:
        cold_out = translator.translate({"engine_rpm": 800, "coolant_temp_c": 40.0})
        if cold_out.shrtft1 == 0.0 and cold_out.longft1 == 0.0:
            cold_defaulted = True
    except PIDValidationError:
        pass

    if got_key_error or cold_defaulted:
        print(
            f"REPRO D13 missing_rpm_key_error={got_key_error},cold_trims_defaulted_zero={cold_defaulted} "
            "vs PIDValidationError"
        )
        return 0
    print("NOREPRO D13")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
