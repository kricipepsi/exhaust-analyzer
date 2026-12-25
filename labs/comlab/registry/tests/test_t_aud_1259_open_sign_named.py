"""T-AUD-1259: when an open sign (T-AUD-1129) withholds the clean verdict, the no-rule text names it.

Before, the abstain said only "The readings match no known fault or healthy pattern", which hid the reason.
Tags: NEW fails on the base; PIN passes on the base and after.
"""

from __future__ import annotations

import pytest

import registry.integration_shim as shim
from registry.integration_shim import _UNKNOWN_NAME, _UNKNOWN_REMEDIATION, _Observation, _translate_to_output

_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}


def _obs(fields: dict, pids: dict) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids={**_CLEAN, **pids}, **fields)


@pytest.mark.parametrize(
    ("fields", "pids", "expected"),
    [
        ({"pending_dtcs": ["P0301"]}, {}, ("pending code P0301",)),
        ({"pending_dtcs": ["P0300", "P0302"]}, {}, ("pending code P0300, P0302",)),
        ({"active_mil": True}, {}, ("the MIL on",)),
        ({}, {"stored_dtc_count": 3.0}, ("3 stored code(s) counted",)),
        ({}, {"pending_dtc_count": 1.0}, ("1 pending code(s) counted",)),
        ({}, {"permanent_dtc_count": 2.0}, ("2 permanent code(s) counted",)),
        ({}, {"mode06_min_margin_pct": -12.0}, ("a failed monitor (Mode $06 margin -12 %)",)),
        ({}, {"mode06_min_margin_pct": -0.5}, ("a failed monitor (Mode $06 margin -0.5 %)",)),
        ({"pending_dtcs": ["P0300"], "active_mil": True}, {}, ("pending code P0300", "the MIL on")),
    ],
    ids=["pending", "pending_two", "mil", "stored_3", "pending_count", "permanent_2", "margin_minus_12",
         "margin_minus_half", "pending_and_mil"],
)
def test_open_signs_named(fields, pids, expected) -> None:
    """NEW: each open sign of T-AUD-1129 is put in words."""
    assert shim._open_signs(_obs(fields, pids)) == expected


@pytest.mark.parametrize(
    ("fields", "pids"),
    [({}, {}), ({"active_mil": False}, {}),
     ({}, {"stored_dtc_count": 0.0, "pending_dtc_count": 0.0, "permanent_dtc_count": 0.0}),
     ({}, {"mode06_min_margin_pct": 0.0}), ({}, {"mode06_min_margin_pct": 5.0})],
    ids=["none", "mil_off", "counts_zero", "margin_0", "margin_5"],
)
def test_closed_signs_name_nothing(fields, pids) -> None:
    """NEW (needs the function): MIL off, zero counts and a margin from 0 up name nothing (R1 of T-AUD-1129)."""
    assert shim._open_signs(_obs(fields, pids)) == ()


def test_sign_named_in_headline_and_advice() -> None:
    """NEW: the no-rule verdict names the sign in the headline, the name and the advice."""
    out = _translate_to_output(None, {}, False, False, (), ("the MIL on",))
    verdict = out["diagnostic_verdict"]
    assert verdict["display_headline"] == f"{_UNKNOWN_NAME}, but the car reports the MIL on"
    assert verdict["fault_name"] == verdict["display_headline"]
    assert "the MIL on" in verdict["actionable_remediation"]
    assert out["performance_analytics"]["severity_level"] == "NOT_ASSESSED"


def test_stored_code_and_sign_both_named() -> None:
    """NEW: a stored code keeps the T-AUD-1109 text and the sign is added after it."""
    out = _translate_to_output(None, {}, False, False, ("P0420",), ("the MIL on",))
    assert out["diagnostic_verdict"]["display_headline"] == (
        f"{_UNKNOWN_NAME}, but the ECU stored P0420; the car also reports the MIL on"
    )


def test_no_sign_text_unchanged() -> None:
    """PIN: with no sign and no stored code the text is the T-AUD-1094 text."""
    verdict = _translate_to_output(None, {}, False, False)["diagnostic_verdict"]
    assert verdict["display_headline"] == _UNKNOWN_NAME
    assert verdict["actionable_remediation"] == _UNKNOWN_REMEDIATION


def test_stored_code_only_text_unchanged() -> None:
    """PIN: a stored code alone keeps the T-AUD-1109 text."""
    verdict = _translate_to_output(None, {}, False, False, ("P0299",))["diagnostic_verdict"]
    assert verdict["display_headline"] == f"{_UNKNOWN_NAME}, but the ECU stored P0299"


def test_router_names_pending_code() -> None:
    """NEW: end to end through the router, a pending P0301 on clean gas abstains and names the code."""
    payload_obs = _obs({"pending_dtcs": ["P0301"]}, {})
    out = _translate_to_output(None, {}, False, shim._reads_healthy(payload_obs), (), shim._open_signs(payload_obs))
    assert out["diagnostic_verdict"]["display_headline"].endswith("but the car reports pending code P0301")
