"""T-AUD-1113: a stored crank/cam correlation code (P0016-P0019) names the cause of bad-combustion gas (CT-007).

era1_011 (a chain slipped by one tooth, P0016 stored) got MF-001. Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_CAM_GAS = {"gas_hc": 400.0, "gas_co": 0.5, "gas_co2": 12.5, "gas_o2": 1.2}  # below the misfire rows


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


@pytest.mark.parametrize(
    ("state", "rule"),
    [
        ("CAM_TIMING_RETARDED_MAP", "CT-009"),
        ("CAM_TIMING_ADVANCED", "CT-010"),
        ("CAM_TIMING_DIRECTION_UNKNOWN", "CT-011"),
    ],
)
@pytest.mark.parametrize("code", ["P0011", "P0016"])  # NEW for P0011; P0016 PIN
def test_gas_that_names_the_cam_fault_keeps_its_own_rule(state, rule, code) -> None:
    assert _winner([code], state, **_CAM_GAS) == rule


@pytest.mark.parametrize("code", ["P0011", "P0016"])
def test_generic_rule_steps_back_on_retarded_maf_gas(code) -> None:  # NEW for P0011; P0016 PIN
    assert _winner([code], "CAM_TIMING_RETARDED_MAF", **_CAM_GAS) in {"CT-001", "CT-005"}


@pytest.mark.parametrize("code", ["P0011", "P0016"])
def test_code_with_no_gas_state_names_cam_timing(code) -> None:
    """With no gas at all the stored code is the only evidence; CT-005 already named the family on it."""
    payload = {"gas_lab_output": None, "dtc_lab_output": {"confirmed_dtcs": [code], "routing_tags": ["VVT_HISTORY"]}}
    assert RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"] == "CT-007"
