"""T-AUD-1164: a CO + CO2 + O2 sum below 14 % is an invalid sample, never an exhaust air leak.

Air dilution adds about 5 % air per 1 % extra O2 and lowers CO + CO2 (gasoline about 15 %), so the sum rises
(Bridge TSN 17; RULINGS W0437, T-AUD-492). The low-triangle leak pre-gate that beat the triangle gate is gone.
Tags: NEW fails on the base (EXHAUST_AIR_LEAK); PIN passes on both.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


def _classify(co: float, co2: float, o2: float, hc: float = 50, nox: float = 30):
    return classify(GasReading(hc=hc, co=co, co2=co2, o2=o2, nox=nox), _DNA, EngineStateBucket.STABILIZED_IDLE,
                    load_ontology())


@pytest.mark.parametrize(("co", "co2", "o2"), [(0.1, 9.0, 3.0), (0.1, 10.8, 3.0)], ids=["sum12.1", "sum13.9"])
def test_low_sum_with_high_o2_is_invalid(co: float, co2: float, o2: float) -> None:
    """NEW: sums 12.1 and 13.9 with O2 above 2 % give SAMPLE_INVALID."""
    assert _classify(co, co2, o2) == (ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID)


def test_diluted_sample_above_the_band_stays_a_leak() -> None:
    """PIN: an air-diluted sample (sum 17.02, O2 5.5) is still EXHAUST_AIR_LEAK."""
    chem, _ = _classify(0.02, 11.5, 5.5, hc=45)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK
