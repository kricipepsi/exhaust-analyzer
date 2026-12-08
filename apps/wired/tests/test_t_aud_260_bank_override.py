"""T-AUD-260 (RULING_T-AUD-256): overrides.number_of_banks reaches GasLab DNA view in wired.

R3 consistent bank count across OBDLab and GasLab; C3 PARTIAL VIN baseline vs override check.
Tags: NEW fails on base fix/T-AUD-259.
"""
from __future__ import annotations

from typing import Any

import pytest
from test_t_aud_1a_inputs import GAS, OBD, TRIAGE

from wired import composition as comp
from wired.composition import diagnose

PARTIAL_VIN = "WVWZZZ1KZ6W000001"
OBD_TWO_BANK = {**OBD, "number_of_banks": 2, "shrtft2": 0.5, "longft2": 1.0}


def _spy_gas_dna_view(monkeypatch: pytest.MonkeyPatch) -> dict[str, Any]:
    seen: dict[str, Any] = {}
    orig = comp._build_gas_dna_view

    def _wrapped(*args: Any, **kwargs: Any) -> Any:
        view = orig(*args, **kwargs)
        seen["gas"] = view
        return view

    monkeypatch.setattr(comp, "_build_gas_dna_view", _wrapped)
    return seen


def test_number_of_banks_override_reaches_gas_dna_view(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """NEW: overrides.number_of_banks=2 propagates through vin_dna into GasLabDnaView."""
    seen = _spy_gas_dna_view(monkeypatch)
    res = diagnose(
        {
            "vin": "UNKNOWNVIN0000000",
            "triage": dict(TRIAGE),
            "gas": dict(GAS),
            "obd": dict(OBD_TWO_BANK),
            "overrides": {"number_of_banks": 2},
        }
    )
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert seen["gas"].number_of_banks == 2


def test_number_of_banks_override_wins_over_partial_decode_and_echoes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """NEW (C3): PARTIAL VIN gives 1 bank without override, then 2 with override and echoes it."""
    seen = _spy_gas_dna_view(monkeypatch)

    res_base = diagnose(
        {
            "vin": PARTIAL_VIN,
            "triage": dict(TRIAGE),
            "gas": dict(GAS),
            "obd": dict(OBD),
            "overrides": {"upstream_o2_type": "NARROWBAND"},
        }
    )
    assert res_base.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert seen["gas"].number_of_banks == 1

    res_over = diagnose(
        {
            "vin": PARTIAL_VIN,
            "triage": dict(TRIAGE),
            "gas": dict(GAS),
            "obd": dict(OBD_TWO_BANK),
            "overrides": {"upstream_o2_type": "NARROWBAND", "number_of_banks": 2},
        }
    )
    assert res_over.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert seen["gas"].number_of_banks == 2
    vehicle_group = next(
        g for g in res_over.user_input_echo_audit.groups if g.screen_id == "vehicle_context"
    )
    assert vehicle_group.fields["override_number_of_banks"] == 2


def test_without_number_of_banks_override_fallback_stays_one(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """NEW: undecodable VIN without number_of_banks override keeps GasLabDnaView at 1 bank."""
    seen = _spy_gas_dna_view(monkeypatch)
    res = diagnose(
        {
            "vin": "UNKNOWNVIN0000000",
            "triage": dict(TRIAGE),
            "gas": dict(GAS),
            "obd": dict(OBD),
        }
    )
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert seen["gas"].number_of_banks == 1
