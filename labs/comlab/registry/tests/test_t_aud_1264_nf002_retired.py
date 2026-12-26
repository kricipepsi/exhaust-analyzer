"""T-AUD-1264: NF-002 ("false lean DTC") is retired; lone P0171 cannot get a green no-fault verdict.

Tags: NEW fails on BASE, PIN passes on both.
The direct router (without apps/wired/wired/composition.py) emits the OPTIMAL_HEALTH sentinel
with winner_rule_id="__NONE__" and fault_family="no_fault" when no rule fires, and on clean gas
with LTFT +15 % ranks EL-001 (0.951) above LC-001 (0.950); end-to-end LC-001 on r1279c is checked
by probe.py.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _route(dtcs: list[str], *, active_mil: bool = False, longft1: float = 0.0):
    payload = {
        "metadata": {"session_id": "00000000-0000-4000-8000-000000000000"},
        "horizon_ctx": "HORIZON_MODERN",
        "degradation_mode": "FULL_FUSION",
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
            "lambda_chem": 1.007,
            "lambda_measured": 1.0,
        },
        "obd_live_data": {
            "normalized_obd_lambda": 1.0,
            "o2_reading_is_zone": True,
            "rpm_state_bucket": "STABILIZED_IDLE",
            "trim_analytics_gate": "VALID",
            "total_trim_correction_delta": longft1,
            "shrtft1": 0.0,
            "longft1": longft1,
            "coolant_temp_c": 90.0,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": dtcs,
            "active_mil": active_mil,
            "routing_tags": ["LEAN_HISTORY"] if "P0171" in dtcs else [],
            "freeze_frame": {},
        },
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)


def test_nf002_not_in_ruleset() -> None:  # NEW
    """NEW: NF-002 is removed from the loaded rule set."""
    rule_ids = {r.rule_id for r in RegistryV2Router().rules}
    assert "NF-002" not in rule_ids
    assert "NF-001" in rule_ids


def test_lone_p0171_mil_on_clean_gas_gives_no_nf_rule() -> None:  # NEW
    """NEW: lone P0171 with MIL on and clean gas yields no NF rule and names P0171."""
    output, diagnostics = _route(["P0171"], active_mil=True)
    verdict = output["diagnostic_verdict"]
    assert diagnostics["winner_rule_id"] == "__NONE__"
    assert not diagnostics["winner_rule_id"].startswith("NF-")
    assert verdict["fault_code"] == "OPTIMAL_HEALTH"
    assert not verdict["fault_code"].startswith("NF-")
    assert "P0171" in verdict["display_headline"]


def test_lone_p0171_with_ltft15_scores_lc001_not_nf002() -> None:  # NEW
    """NEW: lone P0171 with LTFT +15 % does not lose to NF-002 and scores LC-001."""
    output, diagnostics = _route(["P0171"], active_mil=True, longft1=15.0)
    scored_ids = {r["rule_id"] for r in diagnostics["scored_rules"]}
    assert diagnostics["winner_rule_id"] != "NF-002"
    assert diagnostics["winner_rule_id"] in {"LC-001", "EL-001"}
    assert "LC-001" in scored_ids
    assert output["diagnostic_verdict"]["fault_code"] == diagnostics["winner_rule_id"]


def test_healthy_no_dtc_gives_nf001() -> None:  # PIN
    """PIN: a healthy car with no confirmed DTC still certifies NF-001 at 0.93."""
    output, diagnostics = _route([], active_mil=False)
    verdict = output["diagnostic_verdict"]
    assert diagnostics["winner_rule_id"] == "NF-001"
    assert verdict["fault_family"] == "no_fault"
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)
