"""T-AUD-1171: blocked or open-loop live trims are unknown and never read healthy.

Tags: NEW fails on the base (NF-001 fires and _reads_healthy is True); PIN passes on the base and after.
"""

from __future__ import annotations

import pytest
from registry.integration_shim import RegistryV2Router, _build_observation, _reads_healthy


def _payload(
    gate: str | None,
    status: str | None,
    shrtft1: float,
    longft1: float,
) -> dict:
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
            "shrtft1": shrtft1,
            "longft1": longft1,
            "normalized_obd_lambda": 1.0,
            "trim_analytics_gate": gate,
            "fuel_system_status": status,
        },
    }


def _scored_ids(payload: dict) -> set[str]:
    _out, diag = RegistryV2Router().route_case_with_diagnostics(payload)
    return {entry["rule_id"] for entry in diag["scored_rules"]}


@pytest.mark.parametrize(
    ("gate", "status"),
    [
        ("O2_FAULT_ACTIVE", "CL"),
        ("CKP_CMP_FAULT_ACTIVE", "CL"),
        ("OPEN_LOOP", "OL_FAULT"),
        ("OPEN_LOOP", None),
        ("VALID", "OL"),
    ],
)
def test_blocked_or_open_loop_trims_are_not_healthy(gate: str, status: str | None) -> None:
    """NEW: blocked gate or open fuel loop keeps NF-001 from scoring and _reads_healthy is False."""
    payload = _payload(gate, status, 12.0, 13.0)
    assert "NF-001" not in _scored_ids(payload)
    assert _reads_healthy(_build_observation(payload)) is False


def test_valid_closed_loop_neutral_trims_are_healthy() -> None:
    """PIN: VALID gate in closed loop with neutral trims scores NF-001 and _reads_healthy is True."""
    payload = _payload("VALID", "CL", 0.0, 0.0)
    assert "NF-001" in _scored_ids(payload)
    assert _reads_healthy(_build_observation(payload)) is True


def test_valid_closed_loop_high_trims_are_not_healthy() -> None:
    """PIN: VALID gate in closed loop with +12/+13 % trims suppresses NF-001 and _reads_healthy is False."""
    payload = _payload("VALID", "CL", 12.0, 13.0)
    assert "NF-001" not in _scored_ids(payload)
    assert _reads_healthy(_build_observation(payload)) is False
