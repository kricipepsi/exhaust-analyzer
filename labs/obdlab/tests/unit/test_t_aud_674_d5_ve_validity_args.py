"""T-AUD-838 (logic defect T-AUD-674 D5): VEEngine classifies validity from its bucket and dna_view arguments.

_classify_validity read rpm_state_bucket and induction_type from the PID dict, which never carries them, so the
VE faults of wiki section 6.4 could not fire through compute_ve.
"""

from __future__ import annotations

from obdlab.core.ve_engine import VEEngine
from obdlab.schemas.dna_view import (
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)
from obdlab.schemas.vocabulary import RpmStateBucket, VEValidity


def _dna(induction: InductionType) -> ObdLabDnaView:
    return ObdLabDnaView(
        engine_displacement_liters=2.0, air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.NARROWBAND_0_TO_1V, induction_type=induction, confidence=VinConfidence.HIGH,
    )


def _validity(maf: float, map_kpa: float, bucket: RpmStateBucket, induction: InductionType) -> VEValidity:
    pids = {"mass_airflow_gps": maf, "manifold_vacuum_kpa": map_kpa, "engine_rpm": 800, "intake_air_temp_c": 25.0}
    return VEEngine().compute_ve(pids, bucket, _dna(induction))[3]


def test_idle_collapse_fires_from_bucket_argument() -> None:
    """NEW. VE 23.3 % at MAP 55 kPa, stabilised idle. Kills: bucket read from the PID dict again."""
    assert _validity(2.0, 55.0, RpmStateBucket.STABILIZED_IDLE, InductionType.NATURALLY_ASPIRATED) == \
        VEValidity.FAULT_VE_IDLE_COLLAPSE


def test_sensor_skew_fires_for_naturally_aspirated() -> None:
    """NEW. VE 128.3 % at MAP 30 kPa. Kills: induction read from the PID dict again."""
    assert _validity(6.0, 30.0, RpmStateBucket.STABILIZED_IDLE, InductionType.NATURALLY_ASPIRATED) == \
        VEValidity.FAULT_VE_SENSOR_SKEW


def test_sensor_skew_not_for_turbo() -> None:
    """NEW. The same reading on a turbocharged engine is not a skew (the NA gate holds)."""
    assert _validity(6.0, 30.0, RpmStateBucket.STABILIZED_IDLE, InductionType.TURBOCHARGED) == VEValidity.VALID
