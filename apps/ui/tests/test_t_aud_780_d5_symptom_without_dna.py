"""T-AUD-818 (T-AUD-780 D5, twin T-AUD-677 D1): the Primary Symptom inputs work without DNA / VIN.

Tags: NEW fails on the base a112cbca (symptom widgets and triage gated on dna_module).
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ui_payload import build_diagnose_payload

APP = Path(__file__).resolve().parents[1] / "app.py"


def _widgets(**over: Any) -> dict[str, Any]:
    widgets: dict[str, Any] = {
        "vin": "",
        "dna_module": False,
        "gas_module": False,
        "obd_module": False,
        "dtc_module": False,
        "triage_tier_1": "—",
        "triage_tier_2": "—",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
    }
    widgets.update(over)
    return widgets


def test_a_symptom_widget_renders_with_dna_unticked() -> None:
    """NEW (R1): with DNA / VIN unticked the 'Primary symptom (Tier 1)' selectbox still renders."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    next(c for c in at.checkbox if c.label == "DNA / VIN").uncheck()
    at.run()
    assert not at.exception, at.exception
    assert "Primary symptom (Tier 1)" in [s.label for s in at.selectbox]


def test_b_symptom_without_dna_keeps_triage() -> None:
    """NEW (R2): dna_module=False with a selected symptom carries the mapped triage."""
    payload = build_diagnose_payload(
        _widgets(triage_tier_1="🔧 Rough Idle / Shudder", triage_tier_2="Surging / hunting idle")
    )
    triage = payload["triage"]
    assert triage["tier_1"] == "rough_idle_shudder"
    assert triage["occurs_during"] == "always"
    assert triage["engine_state"] == "running"
    assert triage["load_state"] == "idle"


def test_c_no_symptom_without_dna_no_triage() -> None:
    """R3(c): dna_module=False and no symptom selected: no triage, even with the default radio values."""
    assert "triage" not in build_diagnose_payload(_widgets())
