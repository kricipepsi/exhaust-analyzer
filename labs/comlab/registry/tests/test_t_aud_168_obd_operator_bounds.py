"""NEW (T-AUD-168): boundary tests for integration_shim._check_obd_evidence."""
from __future__ import annotations

import pytest

from registry.integration_shim import _check_obd_evidence, _Observation
from registry.schema_v2 import EvidenceTier, OBDEvidence


def _ev(operator, value=None, low=None, high=None):
    return OBDEvidence(pid="map_kpa", operator=operator, value=value,
                       range_low=low, range_high=high, tier=EvidenceTier.GATING)


def _obs(val):
    return _Observation(obd_pids={"map_kpa": val})


@pytest.mark.parametrize(("operator", "reading", "expected"), [
    ("lt", 49.9, True), ("lt", 50.0, False),
    ("le", 50.0, True), ("le", 50.1, False), ("le", 49.9, True),
    ("gt", 50.1, True), ("gt", 50.0, False),
    ("ge", 50.0, True), ("ge", 49.9, False), ("ge", 50.1, True),
    ("eq", 50.0, True), ("eq", 50.1, False), ("eq", 49.9, False),
])
def test_scalar_operator_boundary(operator, reading, expected):
    assert _check_obd_evidence(_ev(operator, value=50.0), _obs(reading)) is expected


@pytest.mark.parametrize(("reading", "expected"), [
    (30.0, True), (70.0, True), (50.0, True), (29.9, False), (70.1, False),
])
def test_in_range_bounds_are_inclusive(reading, expected):
    assert _check_obd_evidence(_ev("in_range", low=30.0, high=70.0), _obs(reading)) is expected


@pytest.mark.parametrize("operator", ["lt", "le", "gt", "ge", "eq", "in_range"])
def test_missing_reading_is_never_satisfied(operator):
    ev = _ev("in_range", low=30.0, high=70.0) if operator == "in_range" else _ev(operator, value=50.0)
    assert _check_obd_evidence(ev, _obs(None)) is False
    assert _check_obd_evidence(ev, _Observation()) is False


@pytest.mark.parametrize("operator", ["lt", "le", "gt", "ge", "eq"])
def test_scalar_without_value_is_never_satisfied(operator):
    ev = OBDEvidence.model_construct(pid="map_kpa", operator=operator, value=None,
                                     range_low=None, range_high=None, tier=EvidenceTier.GATING)
    assert _check_obd_evidence(ev, _obs(50.0)) is False


@pytest.mark.parametrize(("low", "high"), [(None, 70.0), (30.0, None)])
def test_in_range_without_a_bound_is_never_satisfied(low, high):
    ev = OBDEvidence.model_construct(pid="map_kpa", operator="in_range", value=None,
                                     range_low=low, range_high=high, tier=EvidenceTier.GATING)
    assert _check_obd_evidence(ev, _obs(50.0)) is False
