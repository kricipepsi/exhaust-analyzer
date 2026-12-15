"""T-AUD-775 D3 (EF-003 DTC row) and D6 (solo-survivor check per competition group)."""

from __future__ import annotations

import pytest

from registry.integration_shim import route_case_with_diagnostics
from registry.schema_v2 import RuleSet


def _rule(rid: str, group: str, ceiling: float | None = None) -> dict:
    rule = {
        "rule_id": rid,
        "fault_family": "cam_timing",
        "description": "test",
        "competition_group": group,
        "passes_cases": ["X"],
        "chemistry_evidence": [{"state": "VVT_FAILURE", "tier": "GATING"}],
    }
    if ceiling is not None:
        rule["confidence_ceiling"] = ceiling
    return rule


def test_two_solo_groups_without_ceiling_raise() -> None:
    data = {"fault_family": "cam_timing", "rules": [_rule("A-1", "group_a"), _rule("B-1", "group_b")]}
    with pytest.raises(ValueError, match="competition group"):
        RuleSet.model_validate(data)


def test_two_rules_in_one_group_pass() -> None:
    RuleSet.model_validate({"fault_family": "cam_timing", "rules": [_rule("A-1", "group_a"), _rule("A-2", "group_a")]})


def test_solo_group_with_ceiling_passes() -> None:
    rules = [_rule("A-1", "group_a"), _rule("A-2", "group_a"), _rule("B-1", "group_b", 0.8)]
    RuleSet.model_validate({"fault_family": "cam_timing", "rules": rules})


def _ef003_score(codes: list[str]) -> float | None:
    _out, diag = route_case_with_diagnostics(
        {"obd_live_data": {"shrtft1": 0.0, "longft1": 0.0}, "dtc_lab_output": {"confirmed_dtcs": codes}}
    )
    return {r["rule_id"]: r["score"] for r in diag["scored_rules"]}.get("EF-003")


@pytest.mark.parametrize("code", ["P0118", "P0205", "P0206"])
def test_ef003_scores_on_description_codes(code: str) -> None:
    assert _ef003_score([code]) == _ef003_score(["P0113"]) == 0.8
