"""T-AUD-1037: OV-002 (overheating) gates on confirmed over-temperature DTC P0217, not P0128.

SAE J2012 defines P0128 as Coolant Thermostat (Coolant Temperature Below Thermostat
Regulating Temperature) and P0217 as Engine Coolant Over Temperature Condition.
"""

from __future__ import annotations

import pytest


@pytest.fixture(scope="module")
def router():
    from registry.integration_shim import RegistryV2Router

    return RegistryV2Router()


def _scored_rule_ids(router, dtcs: list[str]) -> set[str]:
    payload = {
        "gas_lab_output": {
            "sample_validity": "VALID",
            "chemical_state": "NORMAL_OPERATION",
        },
        "obd_live_data": {
            "coolant_temp_c": 108.0,  # wiki: OBD_VOCABULARY §23.1
        },
        "dtc_lab_output": {"confirmed_dtcs": dtcs},
    }
    _out, diagnostics = router.route_case_with_diagnostics(payload)
    return {r["rule_id"] for r in diagnostics["scored_rules"]}


def test_ov002_does_not_score_with_p0128(router) -> None:
    """Decisive (a): with P0128 (under-temp thermostat), OV-002 must not score."""
    scored = _scored_rule_ids(router, ["P0128"])
    assert "OV-002" not in scored


def test_ov002_scores_with_p0217(router) -> None:
    """Guard (b): with P0217 (coolant over-temperature), OV-002 must score."""
    scored = _scored_rule_ids(router, ["P0217"])
    assert "OV-002" in scored
