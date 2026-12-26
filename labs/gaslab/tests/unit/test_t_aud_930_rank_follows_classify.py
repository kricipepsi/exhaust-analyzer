"""T-AUD-930 (T-AUD-921 residual): D3 reading classifies LEAN_MISFIRE.

On the T-AUD-673 D3 reading (hc=250, co=0.05, co2=11.0, o2=5.0, nox=100), classify()
selects LEAN_MISFIRE via ``_candidate_rank``. Ranking assertions were removed with the
dead ranking module (T-AUD-1285).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_D3_DNA = GasLabDnaView(
    engine_displacement_liters=2.0,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION",
    induction_type="NATURALLY_ASPIRATED",
    upstream_o2_type="NARROWBAND",
    has_catalyst=True,
    egr_equipped=False,
    confidence="HIGH",
)
_D3_READING = GasReading(hc=250, co=0.05, co2=11.0, o2=5.0, nox=100)


@pytest.fixture(scope="module")
def ontology() -> dict:
    """Load the production ontology once for T-AUD-930 tests."""
    return load_ontology()


def test_d3_classify_is_lean_misfire(ontology: dict) -> None:
    """Decisive case: D3 reading classifies LEAN_MISFIRE."""
    chem, _validity = classify(_D3_READING, _D3_DNA, EngineStateBucket.STABILIZED_IDLE, ontology)

    assert chem == ChemicalSignature.LEAN_MISFIRE
