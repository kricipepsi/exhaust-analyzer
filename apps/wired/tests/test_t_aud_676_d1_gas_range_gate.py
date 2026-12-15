"""T-AUD-852 (logic defect T-AUD-676 D1): the wired S3 gate range-checks the gas inputs.

Before the fix an out-of-range gas value raised out of diagnose (GasReading ValueError, a pydantic ValidationError on
lambda_measured, int("") on a blank high-idle value). Now diagnose returns the GAS_INPUT_OUT_OF_RANGE abort naming
each bad value. The bounds are GASLab's and COMLab's own (GasReading, the two GasLabPayload models).
Tags: every test is NEW and fails on the base.
"""

from __future__ import annotations

from typing import Any

import pytest
from test_t_aud_1a_inputs import GAS, _assert_abort, _raw

from wired import composition as wc

_HIGH = {"hc_high": 60, "co_high": 0.2, "co2_high": 14.9, "o2_high": 0.2, "nox_high": 40}


@pytest.mark.parametrize(
    ("over", "named"),
    [
        ({"hc": 25000}, "gas_hc"),  # GasReading 0..20000 ppm
        ({"o2": -1.0}, "gas_o2"),
        ({**_HIGH, "co_high": 20.0}, "gas_co"),  # the high-idle set is checked too
        ({"lambda_measured": 2.5}, "lambda_measured"),  # GASLab GasLabPayload 0.5..2.0
        ({"pre_post_cat_co_delta_pct": -1.0}, "pre_post_cat_co_delta_pct"),  # COMLab GasLabPayload ge 0
    ],
)
def test_out_of_range_gas_aborts(over: dict[str, Any], named: str) -> None:
    """NEW: diagnose returns the abort verdict naming the value, not an exception."""
    _assert_abort(wc.diagnose(_raw(gas=dict(GAS, **over))), "GAS_INPUT_OUT_OF_RANGE", named)


def test_blank_high_idle_value_is_ignored_not_raised() -> None:
    """NEW: a blank hc_high leaves a partial set, which runs as low idle only (T-AUD-1a R3), not int('') ValueError."""
    res = wc.diagnose(_raw(gas={**GAS, **_HIGH, "hc_high": ""}))
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"


def test_in_range_gas_with_high_idle_runs() -> None:
    """NEW (the function is new): a valid low- and high-idle set is not out of range."""
    assert wc._gas_out_of_range_input({}, dict(GAS, **_HIGH, lambda_measured=1.0)) is None
