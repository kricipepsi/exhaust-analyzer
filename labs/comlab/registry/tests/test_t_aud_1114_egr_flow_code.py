"""T-AUD-1114: a stored P0401 with high NOx is an EGR flow fault (LC-006), not a dead catalyst.

era2_006 and era3_007 (P0401, NOx 1100-1200 ppm) had no verdict. Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _winner(codes, **gas):
    gas = {"gas_hc": 80.0, "gas_co": 0.3, "gas_co2": 14.8, "gas_o2": 0.6, "gas_nox": 1200.0, **gas}
    payload = {
        "gas_lab_output": {"chemical_state": None, "sample_validity": "VALID", **gas},
        "dtc_lab_output": {"confirmed_dtcs": codes, "routing_tags": ["EGR_HISTORY"] if codes else []},
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"]


@pytest.mark.parametrize(
    "gas",
    [
        {"lambda_chem": 1.036},  # lean of the window (era2_006)
        {"lambda_chem": 1.0},  # stoichiometric: CF-001 would read the NOx as a dead catalyst
        {"lambda_chem": 1.0, "gas_co2": 13.5},  # with its low-CO2 row too
        {"lambda_chem": 1.0, "gas_nox": 1000.0},  # the edge
    ],
)
def test_p0401_with_high_nox_is_an_egr_fault(gas) -> None:  # NEW
    assert _winner(["P0401"], **gas) == "LC-006"


@pytest.mark.parametrize("nox", [15.0, 999.0])
def test_p0401_without_high_nox_is_not(nox) -> None:  # PIN: a stuck-open valve leaves NOx near 0
    assert _winner(["P0401"], lambda_chem=1.0, gas_nox=nox) != "LC-006"


def test_high_nox_without_the_code_stays_a_catalyst_reading() -> None:  # PIN
    assert _winner([], lambda_chem=1.0) == "CF-001"


def test_catalyst_code_still_fires_the_catalyst_rule() -> None:  # PIN
    assert _winner(["P0401", "P0420"], lambda_chem=1.0, gas_co2=13.5) == "CF-001"
