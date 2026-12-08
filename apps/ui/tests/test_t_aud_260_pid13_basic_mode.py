"""T-AUD-260 (RULING_T-AUD-256): basic mode reads Mode $01 PID $13 O2 sensor locations.

R1 four B1S1/B1S2/B2S1/B2S2 checkboxes in basic mode; R2 pure gate derivation; R3 bank-count override;
C1-C4 plan corrections. Tags: NEW fails on base fix/T-AUD-259.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from ui_payload import (
    FIELD_HELP,
    PID13_SENSOR_KEYS,
    build_diagnose_payload,
    derive_pid13_o2_gates,
)

APP = Path(__file__).resolve().parents[1] / "app.py"
HIGH_VIN = "VF7SA5FR8AW511081"
GAS = {"gas_hc": 80, "gas_co": 0.3, "gas_co2": 14.8, "gas_o2": 0.3, "gas_nox": 50}
OBD_BASE = {
    "obd_engine_rpm": 800,
    "obd_coolant_temp_c": 90.0,
    "obd_calculated_engine_load_pct": 25.0,
    "obd_shrtft1": 1.0,
    "obd_longft1": 2.0,
    "obd_upstream_o2_val": 0.45,
}


def _widgets(**over: Any) -> dict[str, Any]:
    w: dict[str, Any] = {
        "vin": "",
        "dna_module": True,
        "use_decoded_dna": False,
        "vin_confidence": "NONE",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "active_downstream_o2_present": False,
        **GAS,
        **OBD_BASE,
    }
    w.update(over)
    return w


@pytest.mark.parametrize(
    ("widgets", "expected"),
    [
        ({}, (1, False)),
        ({"pid13_b1s1": True}, (1, False)),
        ({"pid13_b1s2": True}, (1, True)),
        ({"pid13_b2s1": True}, (2, False)),
        ({"pid13_b2s2": True}, (2, True)),
        ({"pid13_b2s1": True, "pid13_b2s2": True}, (2, True)),
        (
            {
                "pid13_b1s1": True,
                "pid13_b1s2": True,
                "pid13_b2s1": True,
                "pid13_b2s2": True,
            },
            (2, True),
        ),
    ],
)
def test_derive_pid13_o2_gates_cases(
    widgets: dict[str, Any], expected: tuple[int, bool]
) -> None:
    """NEW: R2 pure gate rule across all 7 PID $13 checkbox combinations."""
    assert derive_pid13_o2_gates(widgets) == expected


def test_pid13_field_help_tooltip() -> None:
    """NEW: R1 shared tooltip explains PID $13 bits 0-3 bank 1, bits 4-7 bank 2, pre/post catalyst."""
    tip = FIELD_HELP["pid13_o2_present"].get_tooltip()
    for fragment in (
        "PID $13",
        "bits 0-3",
        "bank 1",
        "bits 4-7",
        "bank 2",
        "before the catalyst",
        "after it",
    ):
        assert fragment in tip


def test_apptest_basic_mode_pid13_renders_and_gates_fields() -> None:
    """NEW (C4): basic mode renders caption, 4 unticked boxes with shared tooltip, and gates B2/downstream fields."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    assert "O2 sensors present (Mode $01 PID $13)" in [str(c.value) for c in at.caption]

    expected_keys = [k for k, _ in PID13_SENSOR_KEYS]
    boxes = [c for c in at.checkbox if c.key in expected_keys]
    assert {c.key: c.label for c in boxes} == {
        "pid13_b1s1": "B1S1", "pid13_b1s2": "B1S2", "pid13_b2s1": "B2S1", "pid13_b2s2": "B2S2",
    }
    assert all(c.value is False for c in boxes)
    expected_tip = FIELD_HELP["pid13_o2_present"].get_tooltip()
    assert all(c.help == expected_tip for c in boxes)

    ni_keys = [n.key for n in at.number_input]
    assert "obd_stft2" not in ni_keys
    assert "obd_ltft2" not in ni_keys
    assert "obd_o2_dn" not in ni_keys

    at.checkbox(key="pid13_b2s1").check()
    at.checkbox(key="pid13_b1s2").check()
    at.run()
    assert not at.exception

    ni_keys_after = [n.key for n in at.number_input]
    assert "obd_stft2" in ni_keys_after
    assert "obd_ltft2" in ni_keys_after
    assert "obd_o2_dn" in ni_keys_after


def test_apptest_high_decode_hides_pid13_boxes() -> None:
    """NEW: a HIGH VIN decode with use_decoded_dna checked does not render the PID $13 checkboxes."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    at.text_input(key="vin_input").input(HIGH_VIN)
    at.run()
    assert not at.exception
    assert "O2 sensors present (Mode $01 PID $13)" not in [str(c.value) for c in at.caption]
    pid13_keys = {k for k, _ in PID13_SENSOR_KEYS}
    assert not [c for c in at.checkbox if c.key in pid13_keys]


def test_payload_pid13_unticked_preserves_basic_defaults() -> None:
    """NEW: no PID $13 box ticked keeps bank count 1, omits downstream O2, and omits number_of_banks override."""
    payload = build_diagnose_payload(
        _widgets(obd_shrtft2=1.0, obd_longft2=1.0, obd_downstream_o2_v=0.65)
    )
    assert payload["obd"]["number_of_banks"] == 1
    assert payload["obd"]["shrtft2"] is None
    assert payload["obd"]["longft2"] is None
    assert "downstream_o2_v" not in payload["obd"]
    assert "number_of_banks" not in payload.get("overrides", {})


def test_payload_pid13_ticked_sends_banks_and_override() -> None:
    """NEW (C1/C2): ticked PID $13 boxes in basic mode forward active_* bank/O2 values and number_of_banks override."""
    payload = build_diagnose_payload(
        _widgets(
            active_number_of_banks=2,
            active_downstream_o2_present=True,
            pid13_b2s1=True,
            pid13_b1s2=True,
            obd_shrtft2=1.0,
            obd_longft2=1.5,
            obd_downstream_o2_v=0.65,
        )
    )
    assert payload["obd"]["shrtft2"] == 1.0
    assert payload["obd"]["longft2"] == 1.5
    assert payload["obd"]["downstream_o2_v"] == 0.65
    assert payload["overrides"]["number_of_banks"] == 2


def test_payload_high_decode_ignores_pid13_boxes() -> None:
    """NEW (C1/C2): a HIGH decode with ticked PID $13 keys emits no number_of_banks override and uses DNA gates."""
    payload = build_diagnose_payload(
        _widgets(
            vin=HIGH_VIN,
            dna_module=True,
            use_decoded_dna=True,
            vin_confidence="HIGH",
            active_number_of_banks=1,
            active_downstream_o2_present=False,
            pid13_b2s1=True,
            pid13_b1s2=True,
            obd_downstream_o2_v=0.65,
        )
    )
    assert payload["obd"]["number_of_banks"] == 1
    assert "downstream_o2_v" not in payload["obd"]
    assert "number_of_banks" not in payload.get("overrides", {})


def test_apptest_run_forwards_pid13_ticks(monkeypatch: pytest.MonkeyPatch) -> None:
    """NEW (correction 1): ticks made in the app reach the payload as the GasLab bank override (a blank form sends no obd block).

    validate_widgets is stubbed so the run reaches build_diagnose_payload with an otherwise blank form.
    Mutant: drop `**pid13_values` from the app's widgets dict -> no number_of_banks override.
    """
    import ui_payload
    from streamlit.testing.v1 import AppTest

    monkeypatch.setattr(ui_payload, "validate_widgets", lambda widgets: [])
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    at.checkbox(key="pid13_b2s1").check()
    at.run()
    next(b for b in at.button if b.label == "🔬 Run Diagnostic Seam").click()
    at.run()
    assert not at.exception
    payload = at.session_state["raw_payload"]
    assert payload["overrides"]["number_of_banks"] == 2
