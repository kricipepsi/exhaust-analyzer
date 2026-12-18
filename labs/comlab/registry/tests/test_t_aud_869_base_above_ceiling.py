"""T-AUD-869 (T-AUD-775 D7): a Rule whose base_weight is above its confidence_ceiling does not validate."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from registry.schema_v2 import FaultFamily, Rule


def _rule(base_weight: float, ceiling: float | None) -> Rule:
    return Rule(
        rule_id="T869-001",
        fault_family=FaultFamily.NO_FAULT,
        description="T-AUD-869 unit-test rule",
        base_weight=base_weight,
        competition_group="no_fault",
        confidence_ceiling=ceiling,
        passes_cases=["UNIT-869"],
    )


def test_base_above_ceiling_raises() -> None:
    """Decisive: base 0.85 over ceiling 0.8 (the D7 shape) raises a ValueError naming the rule and the row."""
    with pytest.raises(ValidationError) as exc:
        _rule(0.85, 0.8)
    assert isinstance(exc.value, ValueError)
    msg = str(exc.value)
    assert "T869-001" in msg and "0.85" in msg and "0.8" in msg and "T-AUD-869" in msg


def test_no_ceiling_validates() -> None:
    """Guard: a rule with no ceiling validates at any base weight."""
    assert _rule(0.85, None).confidence_ceiling is None


def test_base_equal_to_ceiling_validates() -> None:
    """Guard: base equal to the ceiling validates."""
    assert _rule(0.8, 0.8).base_weight == pytest.approx(0.8)
