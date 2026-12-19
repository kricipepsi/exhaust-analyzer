"""Regression test for T-AUD-1033: detect() drops unread parameters."""

from __future__ import annotations

import inspect

from comlab.core.perception_contradiction import detect


def test_detect_signature_drops_unread_params() -> None:
    """detect() holds neither downstream_trim_role nor has_catalyst."""
    params = inspect.signature(detect).parameters
    assert "downstream_trim_role" not in params
    assert "has_catalyst" not in params
