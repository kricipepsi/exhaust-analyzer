"""T-AUD-1121: ``diagnose`` says "No fault detected" only when the 2500 RPM gas, when given, is valid and clean.

Tags: NEW fails on the base ("No fault detected" with bad 2500 RPM gas); PIN passes on the base and after.
"""

from __future__ import annotations

import copy

import pytest

from wired.composition import diagnose
from wired.run_case import load_case

_NO_FAULT = "No fault detected"
_GAS = {
    "hc": 15, "co": 0.05, "co2": 15.2, "o2": 0.2, "nox": 20,
    "hc_high": 10, "co_high": 0.05, "co2_high": 15.3, "o2_high": 0.1, "nox_high": 20,
    "engine_state": "STABILIZED_IDLE", "lambda_measured": 1.0,
}


def _headline(high: dict) -> str:
    raw = copy.deepcopy(load_case("MW-002"))
    raw["triage"].pop("csv_primary_symptom", None)
    raw["gas"] = {**_GAS, **high}
    return diagnose(raw).diagnostic_verdict.display_headline


@pytest.mark.parametrize(
    "high",
    [
        {"hc_high": 900, "o2_high": 3.0, "co2_high": 12.5},
        {"co_high": 4.0, "co2_high": 12.5},
        {"hc_high": 0, "co_high": 0, "co2_high": 0.04, "o2_high": 20.9, "nox_high": 0},
    ],
    ids=["hc900", "co4", "ambient_air"],
)
def test_bad_high_idle_gas_is_not_no_fault(high):
    """NEW: bad or invalid 2500 RPM gas gives no "No fault detected"."""
    assert _headline(high) != _NO_FAULT


def test_clean_high_idle_gas_is_no_fault():
    """PIN: clean 2500 RPM gas keeps "No fault detected"."""
    assert _headline({}) == _NO_FAULT
