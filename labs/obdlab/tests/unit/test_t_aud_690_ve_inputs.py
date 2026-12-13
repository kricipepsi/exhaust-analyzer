"""Unit tests for T-AUD-690: OBDLab VE engine inputs (R1-R4).

Covers:
- R1 (F-C3-5): IAT 0.0 °C uses 0.0 °C, not 25.0 °C fallback; None still defaults to 25.0 °C.
- R2 (F-C3-19): Zero MAP or zero MAF at rpm > 0 returns VEValidity.UNKNOWN and ve_pct == 0.0.
- R3 (F-C3-14): Out-of-bound computed VE (> 200.0) returns VEValidity.UNKNOWN, 0.0 sentinel,
  logs a warning naming the raw value, and does not raise Pydantic ValidationError in translate().
- R4 (F-D1-3): FAULT_MAF_CONTAMINATION fires at STRESS_IDLE only, not REGULATORY_HIGH_IDLE.
"""

from __future__ import annotations

import logging

import pytest

from obdlab.core.sensor_signal_translator import SensorSignalTranslator
from obdlab.core.ve_engine import VEEngine
from obdlab.schemas.dna_view import (
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)
from obdlab.schemas.vocabulary import RpmStateBucket, VEValidity


def _dual_dna() -> ObdLabDnaView:
    return ObdLabDnaView(
        engine_displacement_liters=2.0,
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.NARROWBAND_0_TO_1V,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )


def _base_raw_pids(**overrides: object) -> dict[str, object]:
    pids: dict[str, object] = {
        "engine_rpm": 800,
        "coolant_temp_c": 90.0,
        "calculated_engine_load_pct": 20.0,
        "mass_airflow_gps": 4.17,
        "manifold_vacuum_kpa": 50.0,
        "intake_air_temp_c": 25.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "number_of_banks": 1,
        "fuel_sys_status": "Closed_Loop",
        "pid_oxygen_sensor_volts": 0.45,
        "active_dtcs": [],
        "drive_cycles_since_clear": 5,
    }
    pids.update(overrides)
    return pids


def test_r1_iat_zero_uses_zero_c_not_25c() -> None:
    """R1 (F-C3-5): IAT 0.0 °C must not fall back to 25.0 °C; None still uses 25.0 °C."""
    translator = SensorSignalTranslator()
    dna = _dual_dna()

    p0 = translator.translate(_base_raw_pids(intake_air_temp_c=0.0), dna)
    p001 = translator.translate(_base_raw_pids(intake_air_temp_c=0.01), dna)
    p25 = translator.translate(_base_raw_pids(intake_air_temp_c=25.0), dna)

    assert abs(p0.ve_pct - p001.ve_pct) < 0.1
    assert p0.ve_pct != pytest.approx(p25.ve_pct, abs=0.5)
    assert p0.ve_validity == p001.ve_validity

    # Missing IAT (None) still uses the 25.0 °C default
    engine = VEEngine()
    pids_none = {
        "mass_airflow_gps": 4.17,
        "manifold_vacuum_kpa": 50.0,
        "engine_rpm": 800,
        "intake_air_temp_c": None,
        "rpm_state_bucket": RpmStateBucket.STABILIZED_IDLE.value,
    }
    pids_25 = {**pids_none, "intake_air_temp_c": 25.0}
    ve_none, _, _, _ = engine.compute_ve(pids_none, RpmStateBucket.STABILIZED_IDLE, dna)
    ve_25, _, _, _ = engine.compute_ve(pids_25, RpmStateBucket.STABILIZED_IDLE, dna)
    assert ve_none == pytest.approx(ve_25)


def test_r2_zero_map_or_maf_at_running_rpm_is_unknown() -> None:
    """R2 (F-C3-19): Zero MAP or MAF with rpm > 0 gives ve_validity UNKNOWN and ve_pct 0.0."""
    translator = SensorSignalTranslator()
    dna = _dual_dna()

    p_zero_map = translator.translate(_base_raw_pids(manifold_vacuum_kpa=0.0), dna)
    assert p_zero_map.ve_validity == VEValidity.UNKNOWN
    assert p_zero_map.ve_pct == 0.0

    p_zero_maf = translator.translate(_base_raw_pids(mass_airflow_gps=0.0), dna)
    assert p_zero_maf.ve_validity == VEValidity.UNKNOWN
    assert p_zero_maf.ve_pct == 0.0


def test_r3_out_of_bound_ve_returns_unknown_and_warns(caplog: pytest.LogCaptureFixture) -> None:
    """R3 (F-C3-14): Computed VE > 200% returns UNKNOWN + 0.0 sentinel and logs raw value."""
    translator = SensorSignalTranslator()
    dna = _dual_dna()

    with caplog.at_level(logging.WARNING, logger="obdlab.core.ve_engine"):
        payload = translator.translate(_base_raw_pids(mass_airflow_gps=20.0), dna)

    assert payload.ve_validity == VEValidity.UNKNOWN
    assert payload.ve_pct == 0.0
    assert any("256." in rec.getMessage() for rec in caplog.records)


def test_r4_maf_contamination_stress_idle_only() -> None:
    """R4 (F-D1-3): FAULT_MAF_CONTAMINATION fires at STRESS_IDLE only, not REGULATORY_HIGH_IDLE."""
    engine = VEEngine()

    pids_high_idle = {
        "rpm_state_bucket": RpmStateBucket.REGULATORY_HIGH_IDLE.value,
        "total_trim_correction_delta": 20.0,
        "induction_type": InductionType.NATURALLY_ASPIRATED.value,
    }
    assert engine._classify_validity(60.0, pids_high_idle) == VEValidity.VALID

    pids_stress_idle = {
        **pids_high_idle,
        "rpm_state_bucket": RpmStateBucket.STRESS_IDLE.value,
    }
    assert engine._classify_validity(60.0, pids_stress_idle) == VEValidity.FAULT_MAF_CONTAMINATION
