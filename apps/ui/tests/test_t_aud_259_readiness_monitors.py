"""T-AUD-259 (RULING_T-AUD-256): seven per-monitor Mode $01 PID $01 readiness selects in C9.

Tags: NEW fails on the base fix/T-AUD-261 (single readiness_supported_complete_bool select).
"""
from __future__ import annotations

from pathlib import Path

import pytest
from ui_payload import (
    FIELD_HELP,
    READINESS_MONITORS,
    READINESS_STATES,
    build_diagnose_payload,
    derive_readiness_supported_complete,
)

APP = Path(__file__).resolve().parents[1] / "app.py"

_ALL_KEYS = [k for k, _ in READINESS_MONITORS]


def _with_monitors(**overrides: str) -> dict[str, str]:
    base = {k: "Complete" for k in _ALL_KEYS}
    base.update(overrides)
    return base


def _obd_payload(monitors: dict[str, str]) -> dict:
    w = {
        "vin": "WVWZZZ1KZ6W000001",
        "dna_module": False,
        "gas_module": False,
        "obd_module": True,
        "dtc_module": False,
        **monitors,
    }
    return build_diagnose_payload(w).get("obd", {})


def test_constants_equal_r1() -> None:
    """NEW: READINESS_MONITORS and READINESS_STATES match R1 order and labels."""
    assert READINESS_MONITORS == (
        ("readiness_catalyst", "Catalyst"),
        ("readiness_heated_catalyst", "Heated catalyst"),
        ("readiness_evap", "EVAP system"),
        ("readiness_secondary_air", "Secondary air"),
        ("readiness_o2_sensor", "O2 sensor"),
        ("readiness_o2_heater", "O2 sensor heater"),
        ("readiness_egr", "EGR system"),
    )
    assert READINESS_STATES == ("—", "Not supported", "Complete", "Not complete")


@pytest.mark.parametrize(
    "widgets,expected",
    [
        ({}, None),
        ({k: "Complete" for k in ("readiness_catalyst", "readiness_heated_catalyst", "readiness_evap", "readiness_secondary_air", "readiness_o2_sensor", "readiness_o2_heater", "readiness_egr")}, True),
        (
            {
                "readiness_catalyst": "Complete",
                "readiness_heated_catalyst": "Not supported",
                "readiness_evap": "Not supported",
                "readiness_secondary_air": "Not supported",
                "readiness_o2_sensor": "Not supported",
                "readiness_o2_heater": "Not supported",
                "readiness_egr": "Not supported",
            },
            True,
        ),
        (
            {
                "readiness_catalyst": "Complete",
                "readiness_heated_catalyst": "Complete",
                "readiness_evap": "Complete",
                "readiness_secondary_air": "Complete",
                "readiness_o2_sensor": "Complete",
                "readiness_o2_heater": "Complete",
                "readiness_egr": "Not complete",
            },
            False,
        ),
        (
            {
                "readiness_catalyst": "—",
                "readiness_heated_catalyst": "—",
                "readiness_evap": "Not complete",
                "readiness_secondary_air": "—",
                "readiness_o2_sensor": "—",
                "readiness_o2_heater": "—",
                "readiness_egr": "—",
            },
            False,
        ),
        (
            {
                "readiness_catalyst": "Complete",
                "readiness_heated_catalyst": "Complete",
                "readiness_evap": "Complete",
                "readiness_secondary_air": "Complete",
                "readiness_o2_sensor": "Complete",
                "readiness_o2_heater": "Complete",
                "readiness_egr": "—",
            },
            None,
        ),
        (
            {
                "readiness_catalyst": "Not supported",
                "readiness_heated_catalyst": "Not supported",
                "readiness_evap": "Not supported",
                "readiness_secondary_air": "Not supported",
                "readiness_o2_sensor": "Not supported",
                "readiness_o2_heater": "Not supported",
                "readiness_egr": "Not supported",
            },
            None,
        ),
    ],
)
def test_derive_readiness_supported_complete(widgets: dict[str, str], expected: bool | None) -> None:
    """NEW: fail-closed derivation from the seven PID $01 monitor states."""
    assert derive_readiness_supported_complete(widgets) is expected


def test_payload_all_complete_sends_true_and_no_monitor_keys() -> None:
    """NEW: all Complete maps to readiness_supported_complete_bool=True and omits monitor keys."""
    obd = _obd_payload(_with_monitors())
    assert obd["readiness_supported_complete_bool"] is True
    for key in _ALL_KEYS:
        assert key not in obd


def test_payload_all_complete_but_egr_unread_omits_readiness() -> None:
    """NEW: any unread monitor abstains (readiness_supported_complete_bool omitted)."""
    obd = _obd_payload(_with_monitors(readiness_egr="—"))
    assert "readiness_supported_complete_bool" not in obd


def test_field_help_readiness_monitor() -> None:
    """NEW: FIELD_HELP replaces readiness_supported_complete_bool with readiness_monitor."""
    assert "readiness_supported_complete_bool" not in FIELD_HELP
    tip = FIELD_HELP["readiness_monitor"].get_tooltip()
    assert "PID $01" in tip


def test_apptest_seven_readiness_selects() -> None:
    """NEW: app.py renders seven selectboxes keyed adv_readiness_<monitor>, each defaulting to —."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    expected_keys = [f"adv_{k}" for k in _ALL_KEYS]
    found = [s for s in at.selectbox if s.key in expected_keys]
    assert [s.key for s in found] == expected_keys
    assert all(s.value == "—" for s in found)


def test_app_forwards_a_selection_to_the_payload(monkeypatch: pytest.MonkeyPatch) -> None:
    """NEW (correction 1): a select set to Not complete reaches the payload the app builds as the derived False.

    validate_widgets is stubbed so the run reaches build_diagnose_payload with an otherwise blank form.
    """
    import ui_payload
    from streamlit.testing.v1 import AppTest

    monkeypatch.setattr(ui_payload, "validate_widgets", lambda widgets: [])
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    at.selectbox(key="adv_readiness_catalyst").select("Not complete")
    next(b for b in at.button if b.label == "🔬 Run Diagnostic Seam").click()
    at.run()
    assert not at.exception
    obd = at.session_state["raw_payload"]["obd"]
    assert obd["readiness_supported_complete_bool"] is False
    assert not {k for k, _ in READINESS_MONITORS} & set(obd)
