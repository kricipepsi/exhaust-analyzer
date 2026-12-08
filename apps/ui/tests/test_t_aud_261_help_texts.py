"""T-AUD-261 (RULING_T-AUD-256): the DTC section warns what a Mode $04 clear erases; the VIN help names Mode $09.

Tags: NEW fails on the base fix/T-AUD-257 (no CLEAR_DTC_WARNING, VIN help without Mode $09).
"""
from __future__ import annotations

from pathlib import Path

from ui_payload import CLEAR_DTC_WARNING, FIELD_HELP

APP = Path(__file__).resolve().parents[1] / "app.py"


def test_clear_warning_names_what_service_04_erases() -> None:
    """NEW: the warning names Mode $04 and each erased item of J1979 Service $04."""
    for item in ("Mode $04", "readiness", "DTCs", "freeze frame", "$05", "$06", "$21", "$30", "$31", "$4D", "$4E"):
        assert item in CLEAR_DTC_WARNING


def test_vin_help_names_mode_09() -> None:
    """NEW: the VIN tooltip says where a scan tool reads the VIN."""
    assert "Mode $09 InfoType $02" in FIELD_HELP["vin"].get_tooltip()


def test_dtc_section_shows_the_warning() -> None:
    """NEW: the DTC expander renders the warning (DTCLab is on by default)."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    assert CLEAR_DTC_WARNING in [str(c.value) for c in at.caption]
