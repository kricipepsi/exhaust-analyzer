"""T-AUD-895 (T-AUD-676 D4): the number_of_banks override reaches the bank-2 gate and OBDLab.

CHARTER B2: the override was written to vin_dna only, but _obd_required_keys and OBDLab read
obd_inputs["number_of_banks"]. Tags: NEW fails on base 2ae84331.
"""
from __future__ import annotations

from typing import Any

from test_t_aud_1a_inputs import GAS, OBD, TRIAGE

from wired.composition import diagnose


def _raw(**over: Any) -> dict[str, Any]:
    raw: dict[str, Any] = {
        "vin": "UNKNOWNVIN0000000",
        "triage": dict(TRIAGE),
        "gas": dict(GAS),
        "obd": dict(OBD),  # number_of_banks 1, shrtft2/longft2 None
    }
    raw.update(over)
    return raw


def test_override_two_banks_adds_bank2_keys_to_obd_gate() -> None:
    """NEW (decisive): override 2 with OBD input 1 makes the gate require shrtft2 and longft2."""
    res = diagnose(_raw(overrides={"number_of_banks": 2}))
    v = res.diagnostic_verdict
    assert v.fault_code == "OBD_INPUT_INCOMPLETE"
    assert "shrtft2" in v.actionable_remediation
    assert "longft2" in v.actionable_remediation


def test_no_override_keeps_obd_one_bank() -> None:
    """Guard: no override keeps OBD input 1, so no bank-2 key is required."""
    res = diagnose(_raw())
    assert res.diagnostic_verdict.fault_code != "OBD_INPUT_INCOMPLETE"
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"


def test_override_does_not_mutate_caller_obd() -> None:
    """Guard: the override is applied to a copy; the caller's OBD dict keeps number_of_banks 1."""
    raw = _raw(overrides={"number_of_banks": 2})
    diagnose(raw)
    assert raw["obd"]["number_of_banks"] == 1
