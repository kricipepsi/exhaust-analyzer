"""T-AUD-257 (operator ruling 2026-12-08): a car outside 1990-2010 is diagnosed in basic mode, and the UI says so.

Tags: NEW fails on the base fix/T-AUD-256 (no YearOutOfScopeError, no basic-mode notice).
"""
from __future__ import annotations

from pathlib import Path

import pytest
from ui_payload import BASIC_MODE_RESULT_NOTICE, OUT_OF_ERA_NOTICE, basic_mode_notice
from wired.composition import VINDecodeError, YearOutOfScopeError, decode_vehicle

APP = Path(__file__).resolve().parents[1] / "app.py"


@pytest.mark.parametrize("vin", ["WVWZZZ1KZBW000001", "WVWZZZAUZFW000001"])
def test_post_2010_vin_raises_out_of_era_through_wired(vin: str) -> None:
    """NEW: decode_vehicle raises the subclass for 2011 (B) and 2015 (F)."""
    with pytest.raises(YearOutOfScopeError):
        decode_vehicle(vin)


def test_out_of_era_is_a_decode_error() -> None:
    """NEW: callers that catch VINDecodeError (wired.diagnose) still catch it."""
    assert issubclass(YearOutOfScopeError, VINDecodeError)


def test_in_era_vin_does_not_raise_out_of_era() -> None:
    """NEW: a 2006 VIN decodes (PARTIAL here) and raises nothing."""
    assert decode_vehicle("WVWZZZ1KZ6W000001").model_year == 2006


@pytest.mark.parametrize("confidence", ["PARTIAL", "NONE"])
def test_basic_mode_notice_for_non_high(confidence: str) -> None:
    """NEW: every non-HIGH run gets the basic-mode result notice, naming the confidence."""
    assert basic_mode_notice(confidence) == BASIC_MODE_RESULT_NOTICE.format(confidence=confidence)
    assert confidence in BASIC_MODE_RESULT_NOTICE.format(confidence=confidence)


def test_no_notice_for_full_mode() -> None:
    """NEW: a HIGH decode is full mode: no notice."""
    assert basic_mode_notice("HIGH") is None


def test_app_wires_both_notices() -> None:
    """NEW: app.py catches the subclass before the generic handler and shows the result notice."""
    text = APP.read_text(encoding="utf-8")
    sub = text.index("except YearOutOfScopeError:")
    generic = text.index('st.warning("VIN decode unavailable')
    assert sub < generic
    assert "st.warning(OUT_OF_ERA_NOTICE)" in text
    assert "basic_mode_notice(meta.vin_confidence)" in text
    assert "1990-2010" in OUT_OF_ERA_NOTICE
