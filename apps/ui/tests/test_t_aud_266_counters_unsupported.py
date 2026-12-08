"""T-AUD-266 (RULING_T-AUD-265): one checkbox says the car does not report PIDs $30/$31.

Ticked, the payload sends obd.clear_counters_unsupported_bool=True and the form shows that C9 relies on readiness
alone; unticked, no key is sent.
Tags: NEW fails on the base fix/T-AUD-265 (no checkbox, no payload key).
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

APP = Path(__file__).resolve().parents[1] / "app.py"
# Verification step 1 runs this file from the repo root, where apps/ui is not on sys.path.
if str(APP.parent) not in sys.path:
    sys.path.insert(0, str(APP.parent))

from ui_payload import FIELD_HELP, build_diagnose_payload  # noqa: E402
L1 = "PIDs $30/$31 not supported by this car"
L2 = "C9 relies on readiness alone: the reset age (warm-ups and distance since clear) is not measured."


def _obd(ticked: bool) -> dict:
    w = {"vin": "WVWZZZ1KZ6W000001", "dna_module": False, "gas_module": False, "obd_module": True,
         "dtc_module": False, "stored_dtc_count": 0, "clear_counters_unsupported": ticked}
    return build_diagnose_payload(w).get("obd", {})


def test_ticked_box_sends_flag() -> None:
    """NEW: a ticked box sends clear_counters_unsupported_bool=True; other entered values are unchanged."""
    obd = _obd(True)
    assert obd["clear_counters_unsupported_bool"] is True
    assert obd["stored_dtc_count"] == 0.0


def test_unticked_box_sends_no_key() -> None:
    """NEW: an unticked box sends no key (C9 then needs the counters)."""
    assert "clear_counters_unsupported_bool" not in _obd(False)


def test_help_names_both_pids() -> None:
    """NEW: the tooltip names PID $30 and PID $31."""
    tip = FIELD_HELP["clear_counters_unsupported"].get_tooltip()
    assert "PID $30" in tip and "PID $31" in tip


@pytest.mark.parametrize("ticked", [True, False])
def test_caption_follows_checkbox(ticked: bool) -> None:
    """NEW: ticking the box renders the L2 caption; unticked, it is absent."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    (box,) = [c for c in at.checkbox if c.key == "adv_clear_counters_unsupported"]
    assert box.label == L1 and box.value is False
    if ticked:
        box.check().run()
        assert not at.exception
    captions = [c.value for c in at.caption]
    assert (L2 in captions) is ticked
