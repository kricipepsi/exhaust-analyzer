"""T-AUD-364: router lifts L3/L4/L5 rank on the lifted score; every reported score is capped by the shim's report_cap.

Each test drives the real shim builder (``route_case_with_diagnostics``, ``render_ranked_rule``) with the scoring
functions patched to fixed pre-lift and lifted scores, so the ``report_cap`` the router reads is built by the shim.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import pytest

import registry.integration_shim as shim
from comlab.analytics.delta_engine import DeltaEngine
from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter
from registry.integration_shim import RegistryV2Router, _Observation
from registry.schema_v2 import FaultFamily, Rule


def _rule(rule_id: str, family: str, base_weight: float, ceiling: float | None) -> Rule:
    return Rule(
        rule_id=rule_id,
        fault_family=FaultFamily(family),
        description="T-AUD-364 unit-test rule",
        base_weight=base_weight,
        competition_group=family,
        confidence_ceiling=ceiling,
        passes_cases=["UNIT-364"],
    )


def _install_shim(
    monkeypatch: pytest.MonkeyPatch,
    rules: list[tuple[Rule, float | None, float]],
) -> None:
    """Install a shim router over *rules*: each is (rule, pre-lift raw score or None, shim score)."""
    router = RegistryV2Router.__new__(RegistryV2Router)
    router._rules = [rule for rule, _, _ in rules]
    raw = {rule.rule_id: pre for rule, pre, _ in rules}
    lifted = {rule.rule_id: score for rule, _, score in rules}
    monkeypatch.setattr(shim, "_DEFAULT_ROUTER", router)
    monkeypatch.setattr(shim, "_build_observation", lambda payload: _Observation())
    monkeypatch.setattr(shim, "_score_rule_raw", lambda rule, obs: raw[rule.rule_id])
    monkeypatch.setattr(shim, "_score_rule", lambda rule, obs: lifted[rule.rule_id])


def _sanitized(symptom: str = "", routing_tags: list[str] | None = None) -> dict[str, Any]:
    request = SimpleNamespace(
        symptom_dna={"_csv_primary_symptom": symptom} if symptom else {},
        dtc_lab_output=SimpleNamespace(routing_tags=routing_tags or []),
    )
    return {"request": request}


def _prior_entry(router: FaultAtlasRouter) -> tuple[str, str]:
    symptom, entry = next((s, e) for s, e in router._prior_table.items() if e["family"] not in ("no_fault",))
    return symptom, entry["family"]


def _discriminator_entry(router: FaultAtlasRouter) -> tuple[str, str]:
    tag, entry = next(iter(router._discriminator_table.items()))
    return tag, entry["family"]


def _other_family(family: str) -> str:
    return next(f.value for f in FaultFamily if f.value not in (family, "no_fault", "non_starter"))


def test_l3_symptom_prior_reported_at_ceiling(monkeypatch: pytest.MonkeyPatch) -> None:
    """L3. Kills: the ``_reported_fault_score`` clamp removed (reports the lifted score)."""
    router = FaultAtlasRouter(PowerLossAnalytics())
    symptom, family = _prior_entry(router)
    pre, ceiling, lifted = 0.85, 0.85, 0.95
    _install_shim(monkeypatch, [(_rule("ZZ-001", family, 0.5, ceiling), pre, pre)])
    out = router.route(_sanitized(symptom=symptom))
    verdict = out.diagnostic_verdict
    assert verdict.fault_code == "ZZ-001"
    assert verdict.confidence_score == pytest.approx(ceiling)
    assert lifted > ceiling


def test_l4_discriminator_reported_at_ceiling(monkeypatch: pytest.MonkeyPatch) -> None:
    """L4. Kills: the ``_reported_fault_score`` clamp removed on the discriminator site (reports 0.95)."""
    router = FaultAtlasRouter(PowerLossAnalytics())
    tag, family = _discriminator_entry(router)
    _install_shim(monkeypatch, [(_rule("ZZ-001", family, 0.5, 0.85), 0.85, 0.85)])
    out = router.route(_sanitized(routing_tags=[tag]))
    assert out.diagnostic_verdict.fault_code == "ZZ-001"
    assert out.diagnostic_verdict.confidence_score == pytest.approx(0.85)


def test_never_lower_router(monkeypatch: pytest.MonkeyPatch) -> None:
    """Pre-lift 0.85 above ceiling 0.80: L1 ranks 0.95, L4 ranks 1.0, the verdict reports 0.85.

    Kills: a shim cap from the bare ceiling (0.80), and a router clamp to the bare ceiling.
    T-AUD-869 re-pin (R3, soft SCOPE): base 0.85 over ceiling 0.80 no longer validates, so the rule has base equal to
    its ceiling and the 0.85 pre-lift is injected through the patched raw score. On a valid rule this cannot happen
    (``_score_rule_raw`` returns ``min(score, ceiling)``), so the test pins the router clamp only (T-AUD-1008).
    """
    router = FaultAtlasRouter(PowerLossAnalytics())
    tag, family = _discriminator_entry(router)
    _install_shim(monkeypatch, [(_rule("ZZ-001", family, 0.80, 0.80), 0.85, 0.95)])
    out = router.route(_sanitized(routing_tags=[tag]))
    assert out.diagnostic_verdict.confidence_score == pytest.approx(0.85)


def test_siblings_and_abstain_use_capped_runner_up(monkeypatch: pytest.MonkeyPatch) -> None:
    """The runner-up is lifted by L4 to 0.89 (within the 0.02 margin of 0.90) but its cap is 0.80.

    Capped: 0.90 - 0.80 clears the margin, so no abstain, and the sibling reports 0.80.
    Kills: the sibling clamp removed, and an uncapped ``top2_score`` (abstains on margin).
    """
    router = FaultAtlasRouter(PowerLossAnalytics())
    tag, lifted_family = _discriminator_entry(router)
    winner_family = _other_family(lifted_family)
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), 0.90, 0.90),
            (_rule("ZZ-002", lifted_family, 0.5, 0.80), 0.79, 0.79),
        ],
    )
    out = router.route(_sanitized(routing_tags=[tag]))
    verdict = out.diagnostic_verdict
    assert verdict.fault_code == "ZZ-001"
    assert verdict.confidence_score == pytest.approx(0.90)
    assert verdict.abstained is False
    siblings = {s.fault_family: s.confidence_score for s in verdict.differential_siblings}
    assert siblings[lifted_family] == pytest.approx(0.80)


def test_l5_render_clamped(monkeypatch: pytest.MonkeyPatch) -> None:
    """L5 promotes the runner-up to 0.99; the re-rendered verdict names it at its 0.85 cap.

    Kills: the L5 render clamp removed (reports 0.99).
    """
    router = FaultAtlasRouter(PowerLossAnalytics(), enable_delta_v2=True)
    family = "misfire"
    winner_family = _other_family(family)
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), 0.90, 0.90),
            (_rule("ZZ-002", family, 0.5, 0.85), 0.80, 0.80),
        ],
    )
    monkeypatch.setattr(DeltaEngine, "compute_delta_signature", staticmethod(lambda request: None))

    def _promote(static_score: float, fault_family: str, signature: object) -> tuple[float, bool]:
        return (0.99, True) if fault_family == family else (static_score, False)

    monkeypatch.setattr(DeltaEngine, "apply_rank_score", staticmethod(_promote))
    out = router.route(_sanitized())
    assert out.diagnostic_verdict.fault_code == "ZZ-002"
    assert out.diagnostic_verdict.confidence_score == pytest.approx(0.85)
