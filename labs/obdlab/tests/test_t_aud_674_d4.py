"""T-AUD-674 D4: wideband passthrough reads canonical `fuel_system_status` (legacy `fuel_sys_status` fallback)."""

from obdlab.core.o2_normalizer import O2Normalizer
from obdlab.schemas.dna_view import (
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)
from obdlab.schemas.vocabulary import FuelSystemStatus, O2FailureMode


def _wideband_dna():
    return ObdLabDnaView(
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.WIDEBAND_LINEAR,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )


def _failure(status_key, status):
    pids = {"pid_wideband_equivalence_ratio": 1.15, "coolant_temp_c": 90.0, status_key: status}
    _, _, failure = O2Normalizer().normalize(pids, _wideband_dna())
    return failure


def test_canonical_fuel_system_status_cl_gives_offset_candidate():
    assert _failure("fuel_system_status", FuelSystemStatus.CL) == O2FailureMode.WIDEBAND_OFFSET_CANDIDATE


def test_legacy_fuel_sys_status_cl_still_gives_offset_candidate():
    assert _failure("fuel_sys_status", FuelSystemStatus.CL) == O2FailureMode.WIDEBAND_OFFSET_CANDIDATE


def test_canonical_fuel_system_status_ol_gives_no_fault():
    assert _failure("fuel_system_status", FuelSystemStatus.OL) == O2FailureMode.NO_FAULT
