"""T-AUD-258 (RULING_T-AUD-256): the form takes PID $31 in km (SAE J1979) and the payload sends the internal miles.

C9 health confirmation needs miles_since_clear >= 200 (integration_shim._health_confirmation_state).
Tags: NEW fails on the base fix/T-AUD-261 (the form took miles and sent them unconverted).
"""
from __future__ import annotations

from pathlib import Path

import pytest
from ui_payload import FIELD_HELP, KM_PER_MILE, build_diagnose_payload

APP = Path(__file__).resolve().parents[1] / "app.py"


def _obd(km: object) -> dict:
    w = {"vin": "WVWZZZ1KZ6W000001", "dna_module": False, "gas_module": False, "obd_module": True,
         "dtc_module": False, "km_since_clear": km}
    return build_diagnose_payload(w).get("obd", {})


@pytest.mark.parametrize("km,miles", [(0, 0.0), (515, 320.0), (321, 199.0), (322, 200.0), (65535, 40722.0)])
def test_km_is_converted_to_miles(km: int, miles: float) -> None:
    """NEW: km / 1.609344, rounded; 321 km stays under the 200-mile C9 gate and 322 km reaches it."""
    assert _obd(km)["miles_since_clear"] == miles


@pytest.mark.parametrize("km", [None, ""])
def test_empty_km_sends_nothing(km: object) -> None:
    """NEW: an empty field sends no miles_since_clear (C9 then abstains on it)."""
    assert "miles_since_clear" not in _obd(km)


def test_constant_and_help_are_km() -> None:
    """NEW: the international mile, and the tooltip names PID $31 and km."""
    assert KM_PER_MILE == 1.609344
    tip = FIELD_HELP["km_since_clear"].get_tooltip()
    assert "PID $31" in tip and "km" in tip
    assert "1.609344" in tip
    assert "miles_since_clear" not in FIELD_HELP


def test_app_field_is_km() -> None:
    """NEW: app.py renders the km field and sends it as km_since_clear."""
    text = APP.read_text(encoding="utf-8")
    assert 'key="adv_km_since_clear"' in text and '"km_since_clear": adv_km_since_clear' in text
    assert "adv_miles_since_clear" not in text


def test_rendered_field_is_0_to_65535_km_step_1() -> None:
    """NEW: the rendered km field has the J1979 PID $31 bounds and whole-km steps."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    (field,) = [n for n in at.number_input if n.key == "adv_km_since_clear"]
    assert (field.min, field.max, field.step) == (0, 65535, 1)
    assert "km" in field.label
