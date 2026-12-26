"""T-AUD-1137: a stored post-cat trim code alone (P2096/P2098) names no located exhaust leak.

EL-002 needs its own gas (EXHAUST_AIR_LEAK) or downstream O2 reading (o2_downstream < 0.45 V).
On healthy gas with no downstream O2 reading, P2096 and P2098 give no EL-002 and the no-rule
headline names the code (T-AUD-1109).
Tags: NEW fails on BASE, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _route(code: str, *, downstream_o2_v: float | None = None, chemical_state: str = "NORMAL_OPERATION"):
    obd: dict[str, float] = {"shrtft1": 0.0, "longft1": 0.0}
    if downstream_o2_v is not None:
        obd["downstream_o2_v"] = downstream_o2_v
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
        "obd_live_data": obd,
        "dtc_lab_output": {
            "confirmed_dtcs": [code],
        },
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)


@pytest.mark.parametrize("code", ["P2096", "P2098"])  # NEW
def test_post_cat_trim_code_alone_gives_no_el002_and_names_code(code: str) -> None:
    """NEW: P2096/P2098 on healthy gas without downstream O2 give no EL-002 and name the code."""
    output, diagnostics = _route(code)
    assert diagnostics["winner_rule_id"] != "EL-002"
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_code"] == "OPTIMAL_HEALTH"
    assert code in verdict["display_headline"]
    assert output["performance_analytics"]["severity_level"] == "NOT_ASSESSED"


def test_p2096_with_lean_downstream_o2_keeps_el002() -> None:  # PIN
    """PIN: P2096 with downstream O2 at 0.30 V (< 0.45 V) keeps EL-002."""
    output, diagnostics = _route("P2096", downstream_o2_v=0.30)
    assert diagnostics["winner_rule_id"] == "EL-002"
    assert output["diagnostic_verdict"]["fault_code"] == "EL-002"
    assert output["diagnostic_verdict"]["confidence_score"] == pytest.approx(0.85)


def test_p2096_with_exhaust_air_leak_gas_scores_el002() -> None:  # PIN
    """PIN: P2096 with EXHAUST_AIR_LEAK chemistry satisfies signal evidence so EL-002 still scores."""
    _output, diagnostics = _route("P2096", chemical_state="EXHAUST_AIR_LEAK")
    scored_ids = {entry["rule_id"] for entry in diagnostics["scored_rules"]}
    assert "EL-002" in scored_ids
