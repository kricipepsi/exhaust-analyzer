"""Probe D14 (T-AUD-674): calculate_sensor_error_delta fabricates 0.0 error on zero W_theo."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab.core.maf_linearity import calculate_sensor_error_delta  # noqa: E402


def main() -> int:
    try:
        delta = calculate_sensor_error_delta(
            maf_stress=10.0,
            w_theo_stress=0.0,
            maf_idle=3.5,
            w_theo_idle=3.0,
        )
    except (ValueError, ZeroDivisionError):
        print("NOREPRO D14")
        return 1

    if delta is not None and abs(delta) > 0.0:
        print(
            f"REPRO D14 w_theo_stress=0.0->delta={delta:.2f}% "
            "vs None or ValueError (undefined relative error)"
        )
        return 0
    print("NOREPRO D14")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
