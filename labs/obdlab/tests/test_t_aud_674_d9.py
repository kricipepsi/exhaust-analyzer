"""T-AUD-674 D9: a canonical key present as None does not block unit conversion.

None means absent, as on a canonical key (T-AUD-112). Before the fix,
_apply_unit_conversions tested `canon_key not in inputs`, so
coolant_temp_c=None dropped coolant_temp_f and the output held None.
"""
from __future__ import annotations

from pathlib import Path

import pytest

from obdlab.core.pid_ingestion_validator import PIDIngestionValidator

BOUNDS_PATH = Path(__file__).resolve().parents[1] / "obdlab" / "config" / "physical_sensor_bounds.json"


@pytest.fixture
def validator() -> PIDIngestionValidator:
    return PIDIngestionValidator(BOUNDS_PATH)


def test_coolant_none_canonical_converts_fahrenheit(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert({"coolant_temp_c": None, "coolant_temp_f": 194})
    assert out["coolant_temp_c"] == pytest.approx(90.0)  # (194 - 32) * 5 / 9
    assert "coolant_temp_f" not in out


def test_coolant_none_canonical_after_alternate_converts(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert({"coolant_temp_f": 194, "coolant_temp_c": None})
    assert out["coolant_temp_c"] == pytest.approx(90.0)


def test_map_none_canonical_converts_inhg(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert({"manifold_vacuum_kpa": None, "manifold_vacuum_inhg": 20.0})
    assert out["manifold_vacuum_kpa"] == pytest.approx(101.325 - 20.0 * 3.38639)  # 33.5972
    assert "manifold_vacuum_inhg" not in out


def test_map_none_canonical_after_alternate_converts(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert({"manifold_vacuum_inhg": 20.0, "manifold_vacuum_kpa": None})
    assert out["manifold_vacuum_kpa"] == pytest.approx(101.325 - 20.0 * 3.38639)


def test_guard_present_canonical_wins(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert({"coolant_temp_c": 85.0, "coolant_temp_f": 194})
    assert out["coolant_temp_c"] == 85.0


def test_guard_both_none_stays_none(validator: PIDIngestionValidator) -> None:
    out = validator.validate_and_convert({"coolant_temp_c": None, "coolant_temp_f": None})
    assert out["coolant_temp_c"] is None
