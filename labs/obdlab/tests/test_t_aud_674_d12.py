"""T-AUD-674 D12: commanded_equivalence_ratio rejects bool and non-finite values (T-AUD-844)."""

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.sensor_signal_translator import SensorSignalTranslator
from obdlab.schemas.dna_view import (
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)


def _dna_wideband() -> ObdLabDnaView:
    return ObdLabDnaView(
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.WIDEBAND_LINEAR,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )


def _input(commanded: object) -> dict:
    return {
        "engine_rpm": 800,
        "coolant_temp_c": 90.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "pid_wideband_equivalence_ratio": 1.0,
        "commanded_equivalence_ratio": commanded,
    }


@pytest.mark.parametrize(
    "commanded",
    [True, float("nan"), float("inf")],
    ids=["bool", "nan", "inf"],
)
def test_commanded_equivalence_ratio_rejects_bool_and_non_finite(commanded):
    with pytest.raises(PIDValidationError, match="commanded_equivalence_ratio"):
        SensorSignalTranslator().translate(_input(commanded), _dna_wideband())
