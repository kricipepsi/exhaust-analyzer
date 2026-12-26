"""T-AUD-1334 (T-AUD-1307 review F1): the ontology HC boxes end at the analyser envelope, 30,000 ppm.

Their upper bound was the old 20,000 ppm cap, not a fault threshold (the wiki gives only lower bounds such as "> 200 ppm").
After T-AUD-1307 raised the input cap, a reading at 20,001 ppm fell out of every box (UNCLASSIFIED).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 4",
    fuel_delivery_type="PORT", induction_type="NA", upstream_o2_type="WIDEBAND", has_catalyst=True,
    egr_equipped=False, confidence="HIGH",
)


def _hc_maxima(node: object) -> list[float]:
    if isinstance(node, dict):
        found = [node["hc"]["max"]] if isinstance(node.get("hc"), dict) and "max" in node["hc"] else []
        return found + [m for v in node.values() for m in _hc_maxima(v)]
    if isinstance(node, list):
        return [m for v in node for m in _hc_maxima(v)]
    return []


def test_no_hc_box_ends_at_the_old_cap() -> None:
    maxima = _hc_maxima(load_ontology())
    assert 20000 not in maxima
    assert maxima.count(30000) == 16


@pytest.mark.parametrize("gas", [
    {"co": 1.0, "co2": 12.0, "o2": 1.0, "nox": 1000},  # review F1: CF-001 lost POA_SIGNATURE at 20,001
    {"co": 3.0, "co2": 12.0, "o2": 0.3, "nox": 20},
])
def test_state_at_20001_equals_state_at_20000(gas: dict) -> None:
    def state(hc: int):
        return classify(GasReading(hc=hc, **gas), DNA, EngineStateBucket.STABILIZED_IDLE, load_ontology())[0]

    assert state(20_001) == state(20_000)
