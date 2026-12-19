"""T-AUD-1038: SF-007 (O2 sensor heater circuit) requires confirmed heater DTC P0053.

A low O2 voltage plus a lambda perception delta with no heater DTC is not a heater
finding; SF-007's P0053 dtc_evidence row must be GATING rather than SUGGESTIVE.
"""

from __future__ import annotations

import pytest


@pytest.fixture(scope="module")
def router():
    from registry.integration_shim import RegistryV2Router

    return RegistryV2Router()


def _scored_rule_ids(router, dtcs: list[str]) -> set[str]:
    payload = {
        "gas_lab_output": {"sample_validity": "VALID", "chemical_state": "NORMAL_OPERATION"},
        "perception_result": {
            "lambda_perception_delta": 0.08,
            "guard_suppressed": False,
            "bias_verdict": None,
            "qualifiers": [],
        },
        "dtc_lab_output": {"confirmed_dtcs": dtcs, "freeze_frame": {"o2_voltage_b1s1": 0.1}},
    }
    _out, diagnostics = router.route_case_with_diagnostics(payload)
    return {r["rule_id"] for r in diagnostics["scored_rules"]}


def test_sf007_does_not_score_without_heater_dtc(router) -> None:
    """Decisive (a): without P0053, SF-007 must not appear in scored_rules."""
    scored = _scored_rule_ids(router, [])
    assert "SF-007" not in scored


def test_sf007_scores_with_confirmed_p0053(router) -> None:
    """Guard (b): with confirmed P0053, SF-007 must appear in scored_rules."""
    scored = _scored_rule_ids(router, ["P0053"])
    assert "SF-007" in scored
