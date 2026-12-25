"""T-AUD-1186: a permanent DTC is DTC evidence like a confirmed one; a pending DTC is not.

Tags: NEW fails on the base (a permanent code is not seen); PIN passes on the base and after.
"""

from __future__ import annotations

import pytest
from registry.integration_shim import RegistryV2Router, _build_observation, _check_dtc_evidence
from registry.schema_v2 import DTCEvidence


def _payload(confirmed: list[str], pending: list[str], permanent: list[str]) -> dict:
    return {
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
            "lambda_chem": 1.0,
        },
        "obd_live_data": {
            "shrtft1": 0.0,
            "longft1": 0.0,
            "normalized_obd_lambda": 1.0,
            "trim_analytics_gate": "VALID",
            "fuel_system_status": "CL",
        },
        "dtc_lab_output": {"confirmed_dtcs": confirmed, "pending_dtcs": pending, "permanent_dtcs": permanent},
    }


def _check(codes: list[str], strategy: str, confirmed=(), pending=(), permanent=()) -> bool:
    obs = _build_observation(_payload(list(confirmed), list(pending), list(permanent)))
    return _check_dtc_evidence(DTCEvidence(dtc_codes=codes, strategy=strategy), obs)


def _scored_ids(payload: dict) -> set[str]:
    _out, diag = RegistryV2Router().route_case_with_diagnostics(payload)
    return {entry["rule_id"] for entry in diag["scored_rules"]}


@pytest.mark.parametrize(("codes", "strategy", "expected"), [
    (["P0300"], "any_match", True),
    (["P0300"], "all_match", True),
    (["P0420"], "none_present", False),
    ([], "only_codes", False),
])
def test_permanent_code_is_dtc_evidence(codes, strategy, expected):
    """NEW: a permanent-only code counts as an observed code."""
    assert _check(codes, strategy, permanent=["P0300"] if "P0300" in codes else ["P0420"]) is expected


def test_healthy_gas_with_permanent_code_is_not_no_fault():
    """NEW: a permanent P0420 on clean gas gives no NF-001."""
    assert "NF-001" not in _scored_ids(_payload([], [], ["P0420"]))


def test_pending_code_is_not_dtc_evidence():
    """PIN: a pending-only code stays outside the DTC evidence."""
    assert _check(["P0300"], "any_match", pending=["P0300"]) is False


def test_confirmed_code_is_dtc_evidence():
    """PIN: a confirmed code satisfies any_match."""
    assert _check(["P0300"], "any_match", confirmed=["P0300"]) is True


def test_healthy_gas_without_codes_is_no_fault():
    """PIN: clean gas, a VALID closed loop and no code keep NF-001."""
    assert "NF-001" in _scored_ids(_payload([], [], []))
