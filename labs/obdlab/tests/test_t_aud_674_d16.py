"""T-AUD-674 D16: trim aggregator coerces bank 2 and rejects bool and NaN trims.

Before the fix, bank 2 summed raw shrtft2 + longft2, so integer trims gave an
int, and _safe_float checked only None, so True and NaN passed through.
"""
from __future__ import annotations

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.trim_vector_aggregator import TrimVectorAggregator


def test_int_bank2_trims_give_float() -> None:
    b1, b2, delta = TrimVectorAggregator.aggregate(
        {"shrtft1": 1, "longft1": 2, "number_of_banks": 2, "shrtft2": 3, "longft2": 4}
    )
    assert type(b1) is float
    assert type(b2) is float
    assert type(delta) is float
    assert (b1, b2, delta) == (3.0, 7.0, -4.0)


@pytest.mark.parametrize("bad", [True, float("nan")])
def test_bank1_bool_or_nan_raises(bad: object) -> None:
    with pytest.raises(PIDValidationError):
        TrimVectorAggregator.aggregate({"shrtft1": bad, "longft1": 2.0})


@pytest.mark.parametrize("bad", [True, float("nan")])
def test_bank2_bool_or_nan_raises(bad: object) -> None:
    with pytest.raises(PIDValidationError):
        TrimVectorAggregator.aggregate(
            {"shrtft1": 1.0, "longft1": 2.0, "number_of_banks": 2, "shrtft2": bad, "longft2": 4.0}
        )
