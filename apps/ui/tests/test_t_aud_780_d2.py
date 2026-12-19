"""T-AUD-883 (T-AUD-780 D2): the Advanced expander renders a field only when its channel is sent.

``build_diagnose_payload`` sends the two pre/post-cat deltas only under GASLab and every other Advanced field only
under OBDLab (FieldMap section 1.2: ticked = the channel is sent to the engine).
Tags: NEW fails on the base 3c6739e7 (the expander renders every field when either box is ticked).
"""
from __future__ import annotations

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"
GAS_KEYS = {"adv_pre_post_cat_hc_delta_ppm", "adv_pre_post_cat_co_delta_pct"}


def _adv_keys(gas: bool, obd: bool) -> set[str]:
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    for box in at.checkbox:
        if box.label == "GASLab":
            box.set_value(gas)
        elif box.label == "OBDLab":
            box.set_value(obd)
    at.run()
    assert not at.exception, at.exception
    widgets = [*at.number_input, *at.selectbox, *at.checkbox]
    return {w.key for w in widgets if w.key and w.key.startswith("adv_")}


def test_gas_only_shows_no_obd_field() -> None:
    """NEW: GASLab ticked, OBDLab unticked: no adv_stft_idle_pct and no gas-delta widgets."""
    keys = _adv_keys(gas=True, obd=False)
    assert "adv_stft_idle_pct" not in keys
    assert not (keys & GAS_KEYS)
    assert keys == set()


def test_obd_only_shows_no_gas_delta() -> None:
    """NEW: OBDLab ticked, GASLab unticked: no adv_pre_post_cat_* widget."""
    keys = _adv_keys(gas=False, obd=True)
    assert not {k for k in keys if k.startswith("adv_pre_post_cat_")}
    assert "adv_stft_idle_pct" in keys


@pytest.mark.parametrize("key", sorted(GAS_KEYS | {"adv_stft_idle_pct"}))
def test_both_ticked_shows_both(key: str) -> None:
    """GUARD: both boxes ticked show OBD fields and omit the removed gas-delta widgets."""
    keys = _adv_keys(gas=True, obd=True)
    if key in GAS_KEYS:
        assert key not in keys
    else:
        assert key in keys
