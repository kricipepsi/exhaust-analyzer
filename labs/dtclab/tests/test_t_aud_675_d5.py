"""Regression tests for T-AUD-675 D5 (T-AUD-851).

A non-finite Mode $06 margin fell through both ``<=`` tests of
``classify_margin`` and classified as ``PASSED``. ``evaluate_monitor`` now
rejects it with ``ValueError``, its existing bad-input convention.
"""

from __future__ import annotations

import pytest

from dtclab.core.data_fusion_sanitizer import _MODE06_DICTIONARY_PATH
from dtclab.core.mode06_evaluator import evaluate_monitor
from dtclab.schemas.vocabulary import Mode06MonitorState


@pytest.mark.parametrize("margin_pct", [float("nan"), float("inf"), float("-inf")])
def test_non_finite_margin_is_rejected(margin_pct: float) -> None:
    with pytest.raises(ValueError):
        evaluate_monitor("MID_01_TID_01", margin_pct, _MODE06_DICTIONARY_PATH)


def test_finite_margin_still_classifies() -> None:
    result = evaluate_monitor("MID_01_TID_01", 50.0, _MODE06_DICTIONARY_PATH)
    assert result.state == Mode06MonitorState.PASSED
