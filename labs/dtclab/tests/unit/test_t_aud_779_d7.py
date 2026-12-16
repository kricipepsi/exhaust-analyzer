"""T-AUD-779 D7: ``DTCSeverityClass`` carries the reserved-surface note.

The enum has no production reader; its docstring says so, in the form
``DTCState`` uses.
"""

from __future__ import annotations

from dtclab.schemas.vocabulary import DTCSeverityClass, DTCState


def test_severity_class_doc_carries_reserved_note() -> None:
    doc = DTCSeverityClass.__doc__ or ""
    assert "reserved contract surface" in doc
    assert "Not consumed by production code" in doc


def test_state_doc_keeps_reserved_note() -> None:
    doc = DTCState.__doc__ or ""
    assert "reserved contract surface" in doc
