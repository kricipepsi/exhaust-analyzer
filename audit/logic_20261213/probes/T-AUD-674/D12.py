"""Probe D12 (T-AUD-674): commanded_equivalence_ratio accepts bool and NaN without PIDValidationError."""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab import SensorSignalTranslator  # noqa: E402
from obdlab.core.exceptions import PIDValidationError  # noqa: E402
from obdlab.schemas.dna_view import (  # noqa: E402
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)


def main() -> int:
    dna = ObdLabDnaView(
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.WIDEBAND_LINEAR,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )
    translator = SensorSignalTranslator()
    base = {
        "engine_rpm": 800,
        "coolant_temp_c": 90.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "pid_wideband_equivalence_ratio": 1.0,
    }
    bool_ok = False
    nan_ok = False
    delta_bool = None
    delta_nan = None
    try:
        res_bool = translator.translate({**base, "commanded_equivalence_ratio": True}, dna)
        delta_bool = res_bool.lambda_perception_delta
        bool_ok = True
    except PIDValidationError:
        pass
    try:
        res_nan = translator.translate({**base, "commanded_equivalence_ratio": float("nan")}, dna)
        delta_nan = res_nan.lambda_perception_delta
        nan_ok = delta_nan is not None and math.isnan(delta_nan)
    except PIDValidationError:
        pass

    if bool_ok or nan_ok:
        print(
            f"REPRO D12 bool_delta={delta_bool},nan_delta={delta_nan} "
            "vs PIDValidationError on bool/non-finite commanded_equivalence_ratio"
        )
        return 0
    print("NOREPRO D12")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
