"""T-AUD-674 D10/D11: integer-typed inputs reject non-integral values.

engine_rpm is `int` in the payload schema (payload.py:38), and misfire keys,
misfire counts and LTFT cell keys are `int` (dict[int, int], dict[int, float]).
Before the fix, engine_rpm=800.5 passed the validator and the others were
truncated by int(...). A whole float (800.0) is accepted, as pydantic lax int does.
"""
from __future__ import annotations

from pathlib import Path

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.pid_ingestion_validator import PIDIngestionValidator

BOUNDS_PATH = Path(__file__).resolve().parents[1] / "obdlab" / "config" / "physical_sensor_bounds.json"


@pytest.fixture
def validator() -> PIDIngestionValidator:
    return PIDIngestionValidator(BOUNDS_PATH)


def test_fractional_engine_rpm_rejected(validator: PIDIngestionValidator) -> None:
    with pytest.raises(PIDValidationError, match="engine_rpm"):
        validator.validate_and_convert({"engine_rpm": 800.5})


def test_fractional_misfire_key_rejected(validator: PIDIngestionValidator) -> None:
    with pytest.raises(PIDValidationError, match="per_cylinder_misfire_counts"):
        validator.validate_and_convert({"per_cylinder_misfire_counts": {1.1: 5}})


def test_fractional_misfire_count_rejected(validator: PIDIngestionValidator) -> None:
    with pytest.raises(PIDValidationError, match="per_cylinder_misfire_counts"):
        validator.validate_and_convert({"per_cylinder_misfire_counts": {1: 2.8}})


def test_fractional_ltft_cell_rejected(validator: PIDIngestionValidator) -> None:
    with pytest.raises(PIDValidationError, match="ltft_cell_vector"):
        validator.validate_and_convert({"ltft_cell_vector": {0.5: 5.0}})


def test_guard_whole_floats_accepted(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert(
        {
            "engine_rpm": 800.0,
            "per_cylinder_misfire_counts": {1.0: 2.0, "2": 3},
            "ltft_cell_vector": {0.0: 5.0, "1": -5.0},
        }
    )
    assert out["engine_rpm"] == 800
    assert out["per_cylinder_misfire_counts"] == {1: 2, 2: 3}
    assert out["ltft_cell_vector"] == {0: 5.0, 1: -5.0}
