"""T-AUD-1056: combustion lambda (Brettschneider with HC left out) beside ``lambda_chem``.

Post-combustion HC from oil cracking in a turbine housing enters the carbon denominator of ``lambda_chem``, pulling
analyser lambda below 1.00 while combustion itself stays stoichiometric (RULING_22_23 023-Q02). The ``POA_SIGNATURE``
route that read it is gone (T-AUD-1323); the payload still carries ``lambda_combustion``.
"""

from __future__ import annotations

import dataclasses

import pytest

from gaslab import brettschneider
from gaslab.contracts import GasReading

def test_a_pin_lambda_chem_and_lambda_combustion() -> None:
    """R3(a): HC 720, O2 0 gives lambda_chem ~0.970 and lambda_combustion ~0.998."""
    reading = GasReading(hc=720, co=0.07, co2=14.8, o2=0.0, nox=50)
    assert brettschneider.lambda_chem(reading) == pytest.approx(0.970, abs=0.001)
    assert brettschneider.lambda_combustion(reading) == pytest.approx(0.998, abs=0.001)
    assert brettschneider.lambda_combustion(reading) == brettschneider.lambda_chem(
        dataclasses.replace(reading, hc=0)
    )
