"""T-AUD-832 (logic defect T-AUD-673 D12): wideband low-O2 reading with positive trim classifies O2_SENSOR_BIASED_LOW.

Ranking assertions were removed with the dead ranking module (T-AUD-1285).
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_DNA_WB = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="WIDEBAND_LINEAR",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


def test_ranked_candidates_agree_with_classify() -> None:
    """Wideband low-O2 reading with positive trim classifies O2_SENSOR_BIASED_LOW."""
    reading = GasReading(hc=50, co=6.0, co2=9.5, o2=0.1, nox=20)
    ontology = load_ontology()
    # T-AUD-975: the reading is also RICH_MIXTURE; a positive fuel trim picks O2_SENSOR_BIASED_LOW
    chem, _ = classify(reading, _DNA_WB, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0)
    assert chem == ChemicalSignature.O2_SENSOR_BIASED_LOW
