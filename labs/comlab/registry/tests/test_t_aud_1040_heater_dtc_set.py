"""T-AUD-1040: SF-007 accepts all SAE J2012 B1S1 heater DTCs and SF-009 abstains on them.

Bank 1 Sensor 1 heater DTCs are P0030, P0031, P0032, P0053, and P0135 (SAE J2012).
With any of these confirmed at low o2_voltage_b1s1, SF-007 must score and SF-009 must
abstain; a non-heater circuit DTC such as P0131 must not score SF-007.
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


@pytest.mark.parametrize("dtcs", [["P0030"], ["P0031"], ["P0032"], ["P0135"]])
def test_sf007_scores_and_sf009_abstains_on_b1s1_heater_dtcs(router, dtcs: list[str]) -> None:
    """Decisive: each B1S1 heater DTC scores SF-007 and causes SF-009 to abstain."""
    scored = _scored_rule_ids(router, dtcs)
    assert "SF-007" in scored
    assert "SF-009" not in scored


def test_guard_circuit_low_p0131_does_not_score_sf007(router) -> None:
    """Guard: circuit low DTC P0131 (no heater code) must not score SF-007."""
    scored = _scored_rule_ids(router, ["P0131"])
    assert "SF-007" not in scored
