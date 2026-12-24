"""T-AUD-1118: a stored MAP sensor code (P0105-P0109) names a sensor fault (SF-010) when the gas names nothing.

era2_010 (P0106, 100 kPa at idle) had no verdict. Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_HEALTHY = {"gas_hc": 15.0, "gas_co": 0.05, "gas_co2": 15.1, "gas_o2": 0.3, "lambda_chem": 1.0}


def _winner(codes, state=None, **gas):
    payload = {
        "gas_lab_output": {"chemical_state": state, "sample_validity": "VALID", **(gas or _HEALTHY)},
        "dtc_lab_output": {"confirmed_dtcs": codes, "routing_tags": []},
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"]


@pytest.mark.parametrize("code", ["P0105", "P0106", "P0107", "P0108", "P0109"])
@pytest.mark.parametrize("state", [None, "NORMAL_OPERATION"])
def test_map_code_names_a_sensor_fault(code, state) -> None:  # NEW
    assert _winner([code], state) == "SF-010"


@pytest.mark.parametrize("code", ["P0104", "P0110"])
def test_neighbour_codes_do_not(code) -> None:  # PIN
    assert _winner([code]) != "SF-010"


def test_a_gas_fault_with_its_own_evidence_still_wins() -> None:  # PIN
    misfire = {"gas_hc": 1900.0, "gas_co": 0.8, "gas_co2": 11.0, "gas_o2": 4.0}
    assert _winner(["P0106"], "IGNITION_MISFIRE", **misfire).startswith("MF-")
