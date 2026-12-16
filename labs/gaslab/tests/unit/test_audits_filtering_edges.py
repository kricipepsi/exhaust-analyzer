"""T-GASA-10 (F-C2-13): the collision audit counts only filtering edges as a resolution path."""

from __future__ import annotations

from gaslab.audits import _separated, find_uncovered_overlaps
from gaslab.ontology_loader import load_ontology
from gaslab.resolution import find_overlaps


def test_note_only_and_physical_check_edges_do_not_separate() -> None:
    """resolution.apply_differentiators: physical_check edges are informational; a note-only edge filters nothing.

    Restated by T-AUD-835 against _separated (the old _has_resolution helper is gone). A route edge only adds its
    target (resolution._append_rpm_routes), so it does not separate a pair either.
    """
    for edge in (
        {"type": "physical_check", "key": "X"},
        {"type": "rpm_differential", "note": "clears at RPM"},
        {"type": "rpm_differential", "appears_in_states": []},
        {"type": "rpm_differential", "route_when_matched": True},
    ):
        assert not _separated({"differentiator_edges": [edge]}, {})


def test_disjoint_state_sets_separate() -> None:
    """Two faults that each appear only in disjoint states never survive together."""
    a = {"differentiator_edges": [{"type": "rpm_differential", "appears_in_states": ["S1"]}]}
    b = {"differentiator_edges": [{"type": "rpm_differential", "appears_in_states": ["S2"]}]}
    assert _separated(a, b)
    assert not _separated(a, dict(a))


def test_egr_dilution_overlaps_are_reported() -> None:
    """The F-C2-13 probe pairs are no longer hidden by EGR_DILUTION_MISFIRE's note-only edge.

    T-AUD-506: the EGR CO box is 0.0-0.5 %. T-AUD-974 moved the RICH_MISFIRE co min to 0.5 %, so the pair
    overlaps again on the co == 0.5 face and is reported. The rule engine gates the fault on requires_dtc.
    """
    ontology = load_ontology()
    overlaps = {frozenset(p) for p in find_overlaps(ontology)}
    uncovered = {frozenset(p) for p in find_uncovered_overlaps(ontology)}
    assert frozenset({"EGR_DILUTION_MISFIRE", "RICH_MISFIRE"}) in overlaps
    assert frozenset({"EGR_DILUTION_MISFIRE", "RICH_MISFIRE"}) in uncovered
    assert frozenset({"EGR_DILUTION_MISFIRE", "INCOMPLETE_COMBUSTION"}) in uncovered
    assert frozenset({"EGR_DILUTION_MISFIRE", "IGNITION_MISFIRE"}) in uncovered
