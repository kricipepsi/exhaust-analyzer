"""T-AUD-840 (logic defect T-AUD-674 D7): VEEngine abstains when intake_air_temp_c is absent.

Before the fix all three strategies put in an invented 25.0 °C (no wiki source, T-AUD-706) and returned a VE.
Tags: NEW fails on the base; PIN passes there and after.
"""

from __future__ import annotations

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

_PIDS = {"mass_airflow_gps": 3.24, "manifold_vacuum_kpa": 32.0, "engine_rpm": 800}


def _dna(strategy: AirMeteringStrategy) -> ObdLabDnaView:
    return ObdLabDnaView(
        engine_displacement_liters=2.0,
        air_metering_strategy=strategy,
        upstream_o2_type=O2SensorType.NARROWBAND_0_TO_1V,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )


_STRATEGIES = [
    AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
    AirMeteringStrategy.MAP_ONLY_SPEED_DENSITY,
    AirMeteringStrategy.MAF_ONLY,
]


@pytest.mark.parametrize("strategy", _STRATEGIES)
def test_no_iat_abstains(strategy: AirMeteringStrategy) -> None:
    """NEW: no intake_air_temp_c gives (None, ..., VEValidity.UNKNOWN)."""
    ve_pct, _, _, validity = VEEngine().compute_ve(dict(_PIDS), RpmStateBucket.STABILIZED_IDLE, _dna(strategy))
    assert ve_pct is None
    assert validity == VEValidity.UNKNOWN


@pytest.mark.parametrize("strategy", _STRATEGIES)
def test_with_iat_computes(strategy: AirMeteringStrategy) -> None:
    """PIN: with a measured IAT every strategy still computes a VE."""
    ve_pct, _, _, _ = VEEngine().compute_ve(
        dict(_PIDS, intake_air_temp_c=30.0), RpmStateBucket.STABILIZED_IDLE, _dna(strategy)
    )
    assert ve_pct is not None
