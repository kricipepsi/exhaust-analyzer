"""T-AUD-1109: when no rule fires, the answer names the stored codes instead of asking for them.

A stored P0299 with near-healthy gas said "match no known pattern ... add the stored DTCs".
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_NAME = "The readings match no known fault or healthy pattern"


def _verdict(state="TIMING_RETARDED", **dtc):
    payload = {
        "gas_lab_output": {"chemical_state": state, "sample_validity": "VALID", "gas_hc": 25.0, "gas_co2": 14.8},
        "dtc_lab_output": dtc,
    }
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(payload)
    assert diagnostics["winner_rule_id"] == "__NONE__"
    return output["diagnostic_verdict"]


@pytest.mark.parametrize(
    ("dtc", "codes"),
    [
        ({"confirmed_dtcs": ["P0299"]}, "P0299"),
        ({"confirmed_dtcs": ["P0507", "P0299"]}, "P0507, P0299"),
        ({"confirmed_dtcs": ["P0299"], "permanent_dtcs": ["P0299", "P2452"]}, "P0299, P2452"),
    ],
)
def test_stored_codes_are_named(dtc, codes) -> None:
    """NEW: headline and advice name each stored code once; the verdict still claims no fault."""
    v = _verdict(**dtc)
    assert v["display_headline"] == v["fault_name"] == f"{_NAME}, but the ECU stored {codes}"
    assert v["actionable_remediation"].startswith(f"Start with the stored codes ({codes})")
    assert "add the" not in v["actionable_remediation"]
    assert v["is_fault_detected"] is False and v["confidence_score"] == 0.0


@pytest.mark.parametrize("dtc", [{"confirmed_dtcs": []}])
def test_without_a_stored_code_the_text_stays(dtc) -> None:
    """PIN: no stored code keeps the old text."""
    v = _verdict(**dtc)
    assert v["display_headline"] == _NAME
    assert "stored DTCs" in v["actionable_remediation"]


def test_pending_code_is_named_as_open_sign() -> None:
    """T-AUD-1259 re-pin: a pending code is not stored, but it is an open sign (T-AUD-1129) and is named."""
    v = _verdict(confirmed_dtcs=[], pending_dtcs=["P0299"])
    assert v["display_headline"] == f"{_NAME}, but the car reports pending code P0299"
