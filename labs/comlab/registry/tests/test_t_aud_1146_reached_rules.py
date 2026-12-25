"""T-AUD-1146: PIN regression tests for slice-1 rules reached via route_case_with_diagnostics.

Each test pins one REACHED rule from T-AUD-1146_unreached_rules.md so its winning
path cannot silently regress. (Zero NEW cases: this row retires no rule and makes
no production edit.)
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_REACHED_CASES = [
    pytest.param(
        "CF-005",
        0.70,
        {
            "gas_lab_output": {
                "chemical_state": "TIMING_RETARDED",
                "sample_validity": "VALID",
                "gas_hc": 80.0,
                "gas_co": 0.2,
                "gas_co2": 14.5,
                "gas_o2": 0.3,
                "gas_nox": 160.0,
            }
        },
        id="CF-005",
    ),
    pytest.param(
        "CS-001",
        0.75,
        {"dtc_lab_output": {"confirmed_dtcs": ["P0562"]}},
        id="CS-001",
    ),
    pytest.param(
        "CT-001",
        0.80,
        {
            "gas_lab_output": {
                "chemical_state": "CAM_TIMING_RETARDED_MAF",
                "sample_validity": "VALID",
                "gas_hc": 400.0,
                "gas_co": 0.5,
                "gas_co2": 12.5,
                "gas_o2": 1.2,
            }
        },
        id="CT-001",
    ),
    pytest.param(
        "CT-002",
        0.80,
        {
            "gas_lab_output": {
                "chemical_state": "VVT_FAILURE",
                "sample_validity": "VALID",
                "gas_hc": 300.0,
                "gas_co": 0.3,
                "gas_co2": 12.5,
                "gas_o2": 1.0,
                "gas_nox": 50.0,
            }
        },
        id="CT-002",
    ),
    pytest.param(
        "CT-005",
        0.80,
        {
            "obd_live_data": {"shrtft1": 0.0, "longft1": 0.0},
            "dtc_lab_output": {"confirmed_dtcs": ["P0010"]},
        },
        id="CT-005",
    ),
    pytest.param(
        "CT-006",
        0.75,
        {
            "gas_lab_output": {
                "chemical_state": "TIMING_RETARDED",
                "sample_validity": "VALID",
                "gas_hc": 50.0,
                "gas_co": 0.2,
                "gas_co2": 14.2,
                "gas_o2": 0.3,
                "gas_nox": 20.0,
            },
            "obd_live_data": {"shrtft1": 8.0, "longft1": 10.0},
            "dtc_lab_output": {"confirmed_dtcs": ["P0013"]},
        },
        id="CT-006",
    ),
    pytest.param(
        "CT-009",
        0.90,
        {
            "gas_lab_output": {
                "chemical_state": "CAM_TIMING_RETARDED_MAP",
                "sample_validity": "VALID",
                "gas_hc": 400.0,
                "gas_co": 0.5,
                "gas_co2": 12.5,
                "gas_o2": 1.2,
            }
        },
        id="CT-009",
    ),
    pytest.param(
        "CT-010",
        0.90,
        {
            "gas_lab_output": {
                "chemical_state": "CAM_TIMING_ADVANCED",
                "sample_validity": "VALID",
                "gas_hc": 400.0,
                "gas_co": 0.4,
                "gas_co2": 14.0,
                "gas_o2": 1.35,
                "gas_nox": 25.0,
            }
        },
        id="CT-010",
    ),
    pytest.param(
        "CT-011",
        0.90,
        {
            "gas_lab_output": {
                "chemical_state": "CAM_TIMING_DIRECTION_UNKNOWN",
                "sample_validity": "VALID",
                "gas_hc": 400.0,
                "gas_co": 0.5,
                "gas_co2": 12.5,
                "gas_o2": 1.2,
            }
        },
        id="CT-011",
    ),
    pytest.param(
        "IF-001",
        1.00,
        {
            "gas_lab_output": {
                "chemical_state": "IGNITION_MISFIRE",
                "sample_validity": "VALID",
                "gas_hc": 150.0,
                "gas_co": 0.3,
                "gas_co2": 12.5,
                "gas_o2": 1.0,
            },
            "obd_live_data": {"shrtft1": 12.0},
            "dtc_lab_output": {"confirmed_dtcs": ["P0351"]},
        },
        id="IF-001",
    ),
    pytest.param(
        "II-001",
        0.95,
        {
            "gas_lab_output": {
                "chemical_state": "SAMPLE_INVALID",
                "sample_validity": "INVALID",
                "gas_hc": 15.0,
                "gas_co": 0.05,
                "gas_co2": 17.0,
                "gas_o2": 0.2,
            }
        },
        id="II-001",
    ),
    pytest.param(
        "II-002",
        0.95,
        {
            "gas_lab_output": {
                "chemical_state": "SAMPLE_INVALID",
                "sample_validity": "INVALID",
                "gas_hc": 10.0,
                "gas_co": 0.01,
                "gas_co2": 2.0,
                "gas_o2": 19.0,
            }
        },
        id="II-002",
    ),
    pytest.param(
        "LC-004",
        0.90,
        {
            "gas_lab_output": {
                "chemical_state": "EGR_STUCK_CLOSED",
                "sample_validity": "VALID",
                "gas_hc": 50.0,
                "gas_co": 0.05,
                "gas_co2": 14.5,
                "gas_o2": 0.5,
                "gas_nox": 200.0,
            }
        },
        id="LC-004",
    ),
]


@pytest.mark.parametrize(("expected_rule", "expected_score", "payload"), _REACHED_CASES)
def test_reached_rule_wins(expected_rule: str, expected_score: float, payload: dict) -> None:
    """PIN: each router-REACHED slice-1 rule wins on its constructed input."""
    out, diag = RegistryV2Router().route_case_with_diagnostics(payload)
    assert diag["winner_rule_id"] == expected_rule
    assert out["diagnostic_verdict"]["confidence_score"] == pytest.approx(expected_score, abs=1e-6)
