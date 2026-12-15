"""Regression tests for T-AUD-811 (T-AUD-674 D2 / T-AUD-779 D2) — absent fuel_system_status stays None."""

from __future__ import annotations

from pathlib import Path

from obdlab.core.analytics_preconditions import AnalyticsPreconditions
from obdlab.core.pid_ingestion_validator import PIDIngestionValidator
from obdlab.schemas.payload import OBDLivePayload
from obdlab.schemas.vocabulary import FuelSystemStatus, TrimAnalyticsGate

CONFIG_PATH = (
    Path(__file__).resolve().parents[2]
    / "obdlab"
    / "config"
    / "physical_sensor_bounds.json"
)


def _valid_payload_kwargs(**overrides: object) -> dict[str, object]:
    data: dict[str, object] = {
        "engine_warmed": True,
        "rpm_state_bucket": "STABILIZED_IDLE",
        "engine_rpm": 850,
        "coolant_temp_c": 90.0,
        "calculated_engine_load_pct": 20.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "total_trim_correction_delta": 0.0,
        "normalized_obd_lambda": 1.0,
        "ve_pct": 80.0,
        "ve_validity": "VALID",
        "trim_analytics_gate": "VALID",
        "maf_status": "REAL_SENSOR_FEED",
        "map_status": "REAL_SENSOR_FEED",
        "o2_failure_mode": "NO_FAULT",
        "fuel_system_status": None,
        "intake_air_temp_c": 25.0,
        "throttle_pos_pct": 5.0,
    }
    data.update(overrides)
    return data


def test_absent_fuel_status_maps_to_none() -> None:
    """R5(a): Validator with neither fuel_system_status nor fuel_sys_status sets both keys to None."""
    validator = PIDIngestionValidator(CONFIG_PATH)
    sanitized = validator.validate_and_convert({"coolant_temp_c": 90.0})
    assert sanitized["fuel_system_status"] is None
    assert sanitized["fuel_sys_status"] is None


def test_payload_accepts_none_fuel_system_status() -> None:
    """R5(b): OBDLivePayload accepts fuel_system_status=None."""
    payload = OBDLivePayload.model_validate(
        _valid_payload_kwargs(fuel_system_status=None)
    )
    assert payload.fuel_system_status is None


def test_warm_absent_fuel_status_gate_returns_open_loop() -> None:
    """R5(c): Trim analytics Gate 2 on warm (ECT 90 C) sanitized PIDs with absent status returns OPEN_LOOP."""
    validator = PIDIngestionValidator(CONFIG_PATH)
    sanitized = validator.validate_and_convert({"coolant_temp_c": 90.0})
    gate = AnalyticsPreconditions.evaluate(sanitized)
    assert gate == TrimAnalyticsGate.OPEN_LOOP


def test_explicit_cl_still_maps_to_closed_loop() -> None:
    """R5(d): Explicit 'CL' input still maps to FuelSystemStatus.CL."""
    validator = PIDIngestionValidator(CONFIG_PATH)
    sanitized = validator.validate_and_convert({"fuel_system_status": "CL"})
    assert sanitized["fuel_system_status"] == FuelSystemStatus.CL
    assert sanitized["fuel_sys_status"] == FuelSystemStatus.CL
