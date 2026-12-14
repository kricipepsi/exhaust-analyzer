"""Probe D11 (T-AUD-674): Misfire counts and LTFT cell vector silently truncate float keys/values."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab.core.exceptions import PIDValidationError  # noqa: E402
from obdlab.core.pid_ingestion_validator import PIDIngestionValidator  # noqa: E402

BOUNDS_PATH = ROOT / "labs/obdlab/obdlab/config/physical_sensor_bounds.json"


def main() -> int:
    validator = PIDIngestionValidator(BOUNDS_PATH)
    try:
        out = validator.validate_and_convert(
            {
                "per_cylinder_misfire_counts": {1.1: 5, 1.9: 2.8},
                "ltft_cell_vector": {0.1: 5.0, 0.9: -5.0},
            }
        )
    except PIDValidationError:
        print("NOREPRO D11")
        return 1

    print(
        f"REPRO D11 misfire={out['per_cylinder_misfire_counts']},ltft={out['ltft_cell_vector']} "
        "vs PIDValidationError on non-integer keys/counts"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
