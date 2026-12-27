"""T-AUD-987: the ranking scale is frozen, so a box edit on one fault does not rescale every specific fault.

The live median widths (T-AUD-673 D3) moved when any box changed, and flipped unrelated pairs: the P3 probe edit
below narrows four other faults and moves the rank of every fault under live medians.
"""

from __future__ import annotations

import copy

import pytest

import gaslab.rule_engine as rule_engine
from gaslab.contracts import EngineStateBucket
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _ranking_specificity

_IDLE = EngineStateBucket.STABILIZED_IDLE
_DNA = GasLabDnaView(
    engine_displacement_liters=1.6, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False,
)
_PROBE_FAULTS = ("CATALYST_NOT_LIGHTING_OFF", "EVAP_CANISTER_SATURATED", "INCOMPLETE_OXIDATION", "EGR_STUCK_OPEN")


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@pytest.fixture(scope="module")
def probe_ontology(ontology: dict) -> dict:
    """P3: narrow o2 and hc on four other faults; the live medians become hc 400, o2 1.5."""
    probe = copy.deepcopy(ontology)
    for name in _PROBE_FAULTS:
        sig = probe["faults"][name]["signature"]
        sig["o2"]["max"] = sig["o2"]["min"] + 0.2
        sig["hc"]["max"] = sig["hc"]["min"] + 100
    return probe


@pytest.mark.parametrize(("name", "expected"), [("O2_SENSOR_BIASED_HIGH", 11.1793), ("NORMAL_OPERATION", 2.1388)])
def test_box_edit_does_not_rescale_unrelated_fault(ontology: dict, probe_ontology: dict, name: str, expected: float) -> None:
    """Kills: live medians (probe 8.2470 / 1.2788)."""
    assert _ranking_specificity(name, ontology["faults"]) == pytest.approx(expected, abs=1e-4)
    assert _ranking_specificity(name, probe_ontology["faults"]) == pytest.approx(expected, abs=1e-4)


def test_scale_is_p1() -> None:
    assert rule_engine._RANKING_SCALE_WIDTHS == {
        "hc": 412.5, "co": 0.55, "co2": 5.0, "o2": 1.45, "nox": 100.0, "lambda": 0.165,
    }
