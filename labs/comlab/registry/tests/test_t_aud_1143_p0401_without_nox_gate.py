"""T-AUD-1143: a stored P0401 names too little EGR flow (LC-006) whatever the idle NOx; idle NOx stays low with too little EGR.

Basis: `C:/4DApp/external_research/answers/22.answer.md:66` (idle NOx near 0; a sticking EGR valve read 13.2 ppm at idle,
1183 under load). Tags: NEW fails on the base (the 1000 ppm idle NOx row keeps LC-006 out); PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _winner(codes, **gas):
    gas = {"gas_hc": 80.0, "gas_co": 0.3, "gas_co2": 14.8, "gas_o2": 0.6, "gas_nox": 1200.0, "lambda_chem": 1.0, **gas}
    payload = {
        "gas_lab_output": {"chemical_state": None, "sample_validity": "VALID", **gas},
        "dtc_lab_output": {"confirmed_dtcs": codes, "routing_tags": ["EGR_HISTORY"] if codes else []},
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"]


@pytest.mark.parametrize("nox", [13.2, 15.0, 999.0])
def test_p0401_with_low_idle_nox_is_an_egr_fault(nox) -> None:  # NEW
    assert _winner(["P0401"], gas_nox=nox) == "LC-006"


def test_p0401_with_high_nox_stays_an_egr_fault() -> None:  # PIN
    assert _winner(["P0401"]) == "LC-006"


def test_low_nox_without_the_code_is_no_egr_fault() -> None:  # PIN
    assert _winner([], gas_nox=15.0) != "LC-006"
