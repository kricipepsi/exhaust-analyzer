"""T-AUD-364: the L1 override lift ranks on the lifted score but reports at most ``max(pre_lift, ceiling)``."""

from __future__ import annotations

import pytest

import registry.integration_shim as shim
from registry.integration_shim import RegistryV2Router, _Observation, _score_rule
from registry.schema_v2 import EvidenceTier, FaultFamily, OBDEvidence, Rule

# C9 SYSTEM_HEALTH_CONFIRMED observation, as in apps/wired/v7/tests/test_c9_health_confirm.py.
_OBS_HEALTHY = _Observation(
    obd_pids={
        "readiness_supported_complete_bool": True,
        "stored_dtc_count": 0,
        "pending_dtc_count": 0,
        "permanent_dtc_count": 0,
        "mode06_min_margin_pct": 93.2,
        "warmup_cycles_since_clear": 26,
        "miles_since_clear": 636.0,
        "stft_idle_pct": 0.4,
        "ltft_idle_pct": -5.8,
        "stft_2500_pct": -0.8,
        "ltft_2500_pct": -2.0,
        **{"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0},  # T-AUD-1130: clean gas
    }
)


def _rule(rule_id: str, base_weight: float, ceiling: float | None) -> Rule:
    return Rule(
        rule_id=rule_id,
        fault_family=FaultFamily.NO_FAULT,
        description="T-AUD-364 unit-test rule",
        base_weight=base_weight,
        competition_group="no_fault",
        confidence_ceiling=ceiling,
        # T-AUD-1130: an NF rule fires under C9 only when its own gate passes
        obd_evidence=[OBDEvidence(pid="hc", operator="le", value=50.0, tier=EvidenceTier.GATING)]
        if rule_id in ("NF-001", "NF-002")
        else [],
        passes_cases=["UNIT-364"],
    )


def _router(rules: list[Rule] | None = None) -> RegistryV2Router:
    if rules is None:
        return RegistryV2Router()
    router = RegistryV2Router.__new__(RegistryV2Router)
    router._rules = list(rules)
    return router


def _route(monkeypatch: pytest.MonkeyPatch, router: RegistryV2Router) -> tuple[dict, dict]:
    monkeypatch.setattr(shim, "_build_observation", lambda payload: _OBS_HEALTHY)
    output, diagnostics = router.route_case_with_diagnostics({})
    return output["diagnostic_verdict"], {r["rule_id"]: r for r in diagnostics["scored_rules"]}


def test_l1_nf001_c9_reports_ceiling(monkeypatch: pytest.MonkeyPatch) -> None:
    """Real NF-001 (ceiling 0.93) under C9: ranks at 1.0, reports 0.93. Kills: the report clamp removed."""
    router = _router()
    nf001 = next(r for r in router.rules if r.rule_id == "NF-001")
    assert _score_rule(nf001, _OBS_HEALTHY) == pytest.approx(1.0)
    verdict, scored = _route(monkeypatch, router)
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)
    assert scored["NF-001"]["score"] == pytest.approx(1.0)
    assert scored["NF-001"]["report_cap"] == pytest.approx(0.93)


def test_l1_no_ceiling_hard_cap(monkeypatch: pytest.MonkeyPatch) -> None:
    """No ceiling: 0.95 + 0.10 crosses 1.0 and reports the 1.0 hard cap. Kills: None read as 0.0 or as pre_lift."""
    verdict, scored = _route(monkeypatch, _router([_rule("NF-001", 0.95, None)]))
    assert scored["NF-001"]["score"] == pytest.approx(1.0)
    assert scored["NF-001"]["report_cap"] == pytest.approx(1.0)
    assert verdict["confidence_score"] == pytest.approx(1.0)


def test_l1_never_lower_base_weight_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    """Base equal to ceiling 0.80: ranks 0.90, reports 0.80.

    T-AUD-869 re-pin (R3, soft SCOPE): the old input, base 0.85 over ceiling 0.80 (the VL-003 shape), no longer
    validates as a Rule. The nearest valid input is base equal to the ceiling."""
    verdict, scored = _route(monkeypatch, _router([_rule("NF-002", 0.80, 0.80)]))
    assert scored["NF-002"]["score"] == pytest.approx(0.90)
    assert scored["NF-002"]["report_cap"] == pytest.approx(0.80)
    assert verdict["confidence_score"] == pytest.approx(0.80)


def test_no_winner_reaches_translation_unchanged(monkeypatch: pytest.MonkeyPatch) -> None:
    """C1 guard: no rule fires, so ``None`` reaches the translation and the verdict is the no-fault sentinel."""
    verdict, scored = _route(monkeypatch, _router([_rule("NF-003", 0.5, 0.9)]))
    assert scored == {}
    assert verdict["is_fault_detected"] is False
    assert verdict["confidence_score"] == pytest.approx(0.0)


@pytest.mark.parametrize(
    ("pre_lift", "ceiling", "expected"),
    [(0.83, 0.93, 0.93), (0.95, 0.85, 0.95), (0.5, None, 1.0)],
)
def test_lift_cap(pre_lift: float, ceiling: float | None, expected: float) -> None:
    """Kills: max/min swapped, and None not mapped to the 1.0 hard cap."""
    from registry.integration_shim import lift_cap

    assert lift_cap(pre_lift, ceiling) == pytest.approx(expected)
