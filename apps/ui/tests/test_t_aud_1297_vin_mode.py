"""T-AUD-1297 — VIN G1 + DNA G3: the selected DNA mode has one owner; no default-spec banner."""

from __future__ import annotations

from pathlib import Path

import pytest

import ui_payload as up

APP = Path(__file__).resolve().parents[1] / "app.py"
HIGH_VIN = "VF7SA5FR8AW511081"  # Citroën 2010, vinlab HIGH
PARTIAL_VIN = "WVWZZZ1KZAP012480"  # v7 era2_015, vinlab PARTIAL


def _form(monkeypatch: pytest.MonkeyPatch, vin: str, untick: bool = False) -> tuple[list[str], list[str]]:
    from streamlit.testing.v1 import AppTest

    seen: list[str] = []
    orig = up.build_diagnose_payload

    def spy(w):  # noqa: ANN001, ANN202
        r = orig(w)
        seen.append(r["vin"])
        return r

    monkeypatch.setattr(up, "build_diagnose_payload", spy)
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    at.text_input(key="vin_input").input(vin)
    at.run()
    success = [str(s.value) for s in at.success]
    if untick:
        for c in at.checkbox:
            if "Use this decoded DNA" in c.label:
                c.uncheck()
        at.run()
    [b for b in at.button if "Run Diagnostic" in b.label][0].click()
    at.run()
    assert not at.exception
    return success, seen


def test_ticked_high_keeps_vin(monkeypatch: pytest.MonkeyPatch) -> None:
    success, seen = _form(monkeypatch, HIGH_VIN)
    assert success == ["Decoded: CITROEN 2010"]
    assert seen == [HIGH_VIN]


def test_rejected_high_is_basic_mode(monkeypatch: pytest.MonkeyPatch) -> None:
    _, seen = _form(monkeypatch, HIGH_VIN, untick=True)
    assert seen == ["UNKNOWNVIN0000000"]


def test_partial_keeps_vin_and_shows_no_banner(monkeypatch: pytest.MonkeyPatch) -> None:
    success, seen = _form(monkeypatch, PARTIAL_VIN)
    assert success == []
    assert seen == [PARTIAL_VIN]


def test_dna_module_off_sends_no_vin() -> None:
    assert up.build_diagnose_payload({"vin": HIGH_VIN, "dna_module": False})["vin"] == "UNKNOWNVIN0000000"
