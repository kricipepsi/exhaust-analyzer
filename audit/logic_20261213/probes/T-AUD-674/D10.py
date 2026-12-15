"""Probe D10 (T-AUD-674): Fractional float engine_rpm passes validator and crashes translate with ValidationError."""
from __future__ import annotations

import sys
from pathlib import Path

from pydantic import ValidationError

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab import SensorSignalTranslator  # noqa: E402
from obdlab.core.exceptions import PIDValidationError  # noqa: E402


def main() -> int:
    try:
        SensorSignalTranslator().translate(
            {
                "engine_rpm": 800.5,
                "coolant_temp_c": 90.0,
                "shrtft1": 0.0,
                "longft1": 0.0,
                "pid_oxygen_sensor_volts": 0.45,
            }
        )
    except PIDValidationError:
        print("NOREPRO D10")
        return 1
    except ValidationError:
        print("REPRO D10 ValidationError on engine_rpm=800.5 vs PIDValidationError")
        return 0
    print("NOREPRO D10")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
