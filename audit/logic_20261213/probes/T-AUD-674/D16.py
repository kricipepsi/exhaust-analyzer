"""Probe D16 (T-AUD-674): TrimVectorAggregator omits _safe_float on bank-2 and accepts bool/NaN."""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab.core.exceptions import PIDValidationError  # noqa: E402
from obdlab.core.trim_vector_aggregator import TrimVectorAggregator  # noqa: E402


def main() -> int:
    b1, b2, _ = TrimVectorAggregator.aggregate(
        {
            "shrtft1": 1,
            "longft1": 2,
            "number_of_banks": 2,
            "shrtft2": 3,
            "longft2": 4,
        }
    )
    b2_is_int = type(b2) is int

    bool_nan_accepted = False
    nan_val = None
    try:
        nan_val, _, _ = TrimVectorAggregator.aggregate(
            {"shrtft1": True, "longft1": float("nan")}
        )
        bool_nan_accepted = math.isnan(nan_val)
    except PIDValidationError:
        pass

    if b2_is_int or bool_nan_accepted:
        print(
            f"REPRO D16 b1_type={type(b1).__name__},b2_type={type(b2).__name__},"
            f"bool_nan_result={nan_val} vs float bank2 and PIDValidationError on bool/NaN"
        )
        return 0
    print("NOREPRO D16")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
