"""T-AUD-1113: a stored crank/cam correlation code (P0016-P0019) names the cause of bad-combustion gas (CT-007).

era1_011 (a chain slipped by one tooth, P0016 stored) got MF-001. Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _winner(codes, state="INCOMPLETE_COMBUSTION", **gas):
    gas = gas or {"gas_hc": 650.0, "gas_co": 0.8, "gas_co2": 11.5, "gas_o2": 2.0}
    payload = {
        "gas_lab_output": {"chemical_state": state, "sample_validity": "VALID", **gas},
        "dtc_lab_output": {"confirmed_dtcs": codes, "routing_tags": ["VVT_HISTORY"] if codes else []},
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"]


@pytest.mark.parametrize("code", ["P0016", "P0017", "P0018", "P0019"])  # NEW
def test_correlation_code_names_cam_timing(code) -> None:
    assert _winner([code]) == "CT-007"


def test_no_code_stays_misfire() -> None:  # PIN
    assert _winner([]) == "MF-001"


def test_solenoid_circuit_code_is_not_a_timing_measurement() -> None:  # PIN
    assert _winner(["P0010"]) != "CT-007"


def test_correlation_code_on_healthy_gas_needs_a_second_row() -> None:  # PIN
    healthy = {"gas_hc": 15.0, "gas_co": 0.05, "gas_co2": 15.1, "gas_o2": 0.3}
    assert _winner(["P0016"], "NORMAL_OPERATION", **healthy) != "CT-007"
