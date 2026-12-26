"""T-AUD-1138: a stored MAF range/performance or low-input code alone (P0101/P0102) gives no LC-003.

P0101 says the MAF disagrees with the ECU's model without naming a direction.
LC-003 needs its own gas (LEAN_MIXTURE) or OBD reading (maf_per_litre < 0.30 or longft1 >= 10.0).
On healthy gas with no airflow comparison and normal trims, P0101 and P0102 give no LC-003 and the
no-rule headline names the code (T-AUD-1109).
Tags: NEW fails on BASE, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _route(code: str, *, longft1: float = 0.0, chemical_state: str = "NORMAL_OPERATION"):
    payload = {
        "gas_lab_output": {
            "chemical_state": chemical_state,
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
        },
        "obd_live_data": {
            "shrtft1": 0.0,
            "longft1": longft1,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": [code],
        },
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)


@pytest.mark.parametrize("code", ["P0101", "P0102"])  # NEW
def test_maf_code_alone_gives_no_lc003_and_names_code(code: str) -> None:
    """NEW: P0101/P0102 on healthy gas with normal trims give no LC-003 and name the code."""
    output, diagnostics = _route(code)
    assert diagnostics["winner_rule_id"] != "LC-003"
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_code"] == "OPTIMAL_HEALTH"
    assert code in verdict["display_headline"]
    assert output["performance_analytics"]["severity_level"] == "NOT_ASSESSED"


def test_p0101_with_high_ltft_keeps_lc003() -> None:  # PIN
    """PIN: P0101 with LTFT +12% (>= 10%) keeps LC-003."""
    output, diagnostics = _route("P0101", longft1=12.0)
    assert diagnostics["winner_rule_id"] == "LC-003"
    assert output["diagnostic_verdict"]["fault_code"] == "LC-003"
