"""T-AUD-1121: GASLab's healthy verdict needs the 2500 RPM reading, when given, to be valid and to read normal.

Tags: NEW fails on the base (NORMAL_OPERATION from the idle box alone); PIN passes on the base and after.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.process import GasLabContext, process

_IDLE = EngineStateBucket.STABILIZED_IDLE
_NORMAL = ChemicalSignature.NORMAL_OPERATION
_HEALTHY = GasReading(hc=15, co=0.05, co2=15.2, o2=0.2, nox=20)
_DNA = GasLabDnaView(
    engine_displacement_liters=1.6, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 3",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


def _state(high: GasReading | None) -> ChemicalSignature:
    return process(_HEALTHY, GasLabContext(dna=_DNA, engine_state=_IDLE, reading_high=high)).chemical_state


@pytest.mark.parametrize(
    "high",
    [
        GasReading(hc=900, co=0.05, co2=12.5, o2=3.0, nox=20),  # misfire HC at 2500
        GasReading(hc=10, co=4.0, co2=12.5, o2=0.1, nox=20),  # rich CO at 2500
        GasReading(hc=0, co=0.0, co2=0.04, o2=20.9, nox=0),  # ambient air: INVALID, dropped
    ],
    ids=["hc900", "co4", "ambient_air"],
)
def test_bad_or_invalid_high_idle_is_not_normal(high):
    """NEW: a 2500 RPM reading that is invalid or not normal blocks the healthy verdict."""
    assert _state(high) is not _NORMAL


@pytest.mark.parametrize(
    "high", [None, GasReading(hc=10, co=0.05, co2=15.3, o2=0.1, nox=20)], ids=["no_high", "clean_high"]
)
def test_clean_or_absent_high_idle_stays_normal(high):
    """PIN: no 2500 RPM reading, or a clean one, keeps NORMAL_OPERATION."""
    assert _state(high) is _NORMAL
