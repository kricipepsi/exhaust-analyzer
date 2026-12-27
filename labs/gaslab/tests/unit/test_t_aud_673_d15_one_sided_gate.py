"""T-AUD-835 (logic defect T-AUD-673 D15): find_uncovered_overlaps reports pairs a one-sided or shared gate keeps.

Before the fix any dna_gate or filtering edge on either fault hid the pair. EGR_STUCK_OPEN (gated egr_equipped=True)
and INCOMPLETE_COMBUSTION (no gate) both survive apply_differentiators on an EGR car, so the pair is uncovered.
Tags: NEW fails on the base; PIN passes there and after.
"""

from __future__ import annotations

from gaslab.audits import _separated, find_uncovered_overlaps
from gaslab.ontology_loader import load_ontology

_EGR = {"dna_gate": {"field": "emissions.egr_equipped", "value": True}}


def test_one_sided_gate_pair_is_reported() -> None:
    """NEW: the probe pair is an uncovered overlap."""
    assert ("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION") in find_uncovered_overlaps(load_ontology())


def test_one_sided_and_shared_gates_do_not_separate() -> None:
    """NEW: a gate on one side, or the same gate on both, leaves a vehicle on which both survive."""
    assert not _separated(_EGR, {})
    assert not _separated(_EGR, dict(_EGR))


def test_exclusive_constraints_separate() -> None:
    """PIN: equals v1 vs equals v2, and equals v vs not_equals v, have no vehicle in common."""
    gdi = {"dna_gate": {"field": "fuel_delivery_type", "value": "GDI"}}
    port = {"dna_gate": {"field": "fuel_delivery_type", "value": "PORT_INJECTION"}}
    not_gdi = {"differentiator_edges": [{"type": "dna", "field": "fuel_delivery_type", "not_equals": "GDI"}]}
    assert _separated(gdi, port)
    assert _separated(gdi, not_gdi)
