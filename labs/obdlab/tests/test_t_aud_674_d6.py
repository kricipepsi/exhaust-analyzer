"""T-AUD-674 D6 (T-AUD-839): VEEngine abstains on non-positive displacement (no ZeroDivisionError)."""

import pytest

from obdlab.core.ve_engine import VEEngine
from obdlab.schemas.dna_view import (
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)
from obdlab.schemas.vocabulary import RpmStateBucket, VEValidity

_PIDS = {
    "mass_airflow_gps": 3.0,
    "manifold_vacuum_kpa": 30.0,
    "engine_rpm": 800,
    "intake_air_temp_c": 25.0,
}


@pytest.mark.parametrize(
    "strategy",
    [
        AirMeteringStrategy.MAF_ONLY,
        AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        AirMeteringStrategy.MAP_ONLY_SPEED_DENSITY,
    ],
)
def test_zero_displacement_abstains(strategy: AirMeteringStrategy) -> None:
    dna = ObdLabDnaView(
        engine_displacement_liters=0.0,
        air_metering_strategy=strategy,
        upstream_o2_type=O2SensorType.NARROWBAND_0_TO_1V,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )
    ve_pct, _, _, validity = VEEngine().compute_ve(dict(_PIDS), RpmStateBucket.STABILIZED_IDLE, dna)
    assert ve_pct is None
    assert validity == VEValidity.UNKNOWN
