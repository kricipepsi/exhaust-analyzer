"""T-AUD-779 D6: the unread GASLab contract enums carry the reserved-surface note."""

from __future__ import annotations

import pytest

from gaslab.contracts import CatalystStatus, GasBehavior, LambdaBand


@pytest.mark.parametrize("enum_cls", [LambdaBand, GasBehavior, CatalystStatus])
def test_unread_enum_docstring_carries_reserved_note(enum_cls: type) -> None:
    """No production code reads these enums, so each docstring says so (pattern: DTCLab ``DTCState``)."""
    doc = enum_cls.__doc__ or ""
    assert "reserved contract surface" in doc
    assert "Not consumed by production code" in doc
