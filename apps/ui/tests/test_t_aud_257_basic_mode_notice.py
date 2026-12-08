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


def _abort(vin_confidence: str):
    """A finished (aborted) result whose meta carries *vin_confidence*; the meta block renders for it."""
    from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
    from comlab.schemas.ingestion import SessionMetadata

    meta = SessionMetadata(session_id="6f1c8a3e-2b4d-4c1e-9f0a-1b2c3d4e5f60", vin_dna_string="WVWZZZ1JZ3W000001",
                           resolved_horizon="HORIZON_MODERN", cylinder_count=4, vin_confidence=vin_confidence)
    return LabPipelineAggregator().abort_incomplete(meta, "ERR-INPUT-001", "Gas readings are missing.")


def test_app_names_out_of_era_and_stays_basic() -> None:
    """NEW: a 2011 VIN shows the out-of-era warning, offers no decoded-DNA box and keeps the basic volts O2 field."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    at.text_input(key="vin_input").input("WVWZZZ1KZBW000001")
    at.run()
    assert not at.exception
    assert OUT_OF_ERA_NOTICE in [str(w.value) for w in at.warning]
    assert not [w for w in at.warning if "VIN decode unavailable" in str(w.value)]
    assert not [c for c in at.checkbox if "Use this decoded DNA" in c.label]
    assert [n.label for n in at.number_input if n.key == "obd_o2_up"] == ["Upstream O₂ (V)"]


@pytest.mark.parametrize("confidence,shown", [("NONE", True), ("PARTIAL", True), ("HIGH", False)])
def test_app_result_shows_basic_notice_unless_high(confidence: str, shown: bool) -> None:
    """NEW: the result meta block shows the basic-mode notice for NONE and PARTIAL, not for HIGH."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.session_state["diagnose_result"] = _abort(confidence)
    at.run()
    assert not at.exception
    notice = BASIC_MODE_RESULT_NOTICE.format(confidence=confidence)
    assert (notice in [str(i.value) for i in at.info]) is shown
