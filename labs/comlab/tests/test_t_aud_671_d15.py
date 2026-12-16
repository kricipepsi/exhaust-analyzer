"""T-AUD-671 D15: the symptom-prior boost applies the ``load_state`` context modifier under its cap.

wiki: 10_differential_and_symptom_prior.md §RULE_SYMPTOM_PRIOR (T-COMV2-CTXMOD-1). The modifier values and the cap are
read from ``config/symptom_prior.yaml``; the shim is patched to one fixed-score rule, as in T-AUD-364.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import pytest

import registry.integration_shim as shim
from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter
from registry.integration_shim import RegistryV2Router, _Observation
from registry.schema_v2 import FaultFamily, Rule

_PRE = 0.5  # unit-test fixture score; the boosted score stays under 1.0 for every modifier in the YAML


def _install_shim(monkeypatch: pytest.MonkeyPatch, family: str) -> None:
    rule = Rule(
        rule_id="ZZ-D15",
        fault_family=FaultFamily(family),
        description="T-AUD-671 D15 unit-test rule",
        base_weight=0.5,
        competition_group=family,
        confidence_ceiling=None,
        passes_cases=["UNIT-D15"],
    )
    router = RegistryV2Router.__new__(RegistryV2Router)
    router._rules = [rule]
    monkeypatch.setattr(shim, "_DEFAULT_ROUTER", router)
    monkeypatch.setattr(shim, "_build_observation", lambda payload: _Observation())
    monkeypatch.setattr(shim, "_score_rule_raw", lambda rule, obs: _PRE)
    monkeypatch.setattr(shim, "_score_rule", lambda rule, obs: _PRE)


def _sanitized(symptom: str, load_state: str | None) -> dict[str, Any]:
    dna: dict[str, Any] = {"_csv_primary_symptom": symptom}
    if load_state is not None:
        dna["environmental_conditions"] = {"load_state": load_state}
    return {"request": SimpleNamespace(symptom_dna=dna, dtc_lab_output=None)}


def _boost(router: FaultAtlasRouter, symptom: str, load_state: str | None) -> float:
    return router.route(_sanitized(symptom, load_state)).diagnostic_verdict.confidence_score - _PRE


def test_load_state_modifier_changes_boost_under_cap(monkeypatch: pytest.MonkeyPatch) -> None:
    """Decisive. Kills: the ``load_state`` modifier unread (idle and transient_acceleration give one boost)."""
    router = FaultAtlasRouter(PowerLossAnalytics())
    entry = router._prior_table["running_rough"]
    modifiers = entry["modifiers"]
    assert modifiers["idle"] != modifiers["transient_acceleration"]
    _install_shim(monkeypatch, entry["family"])
    idle = _boost(router, "running_rough", "idle")
    accel = _boost(router, "running_rough", "transient_acceleration")
    cap = router._max_symptom_prior_weight
    assert idle == pytest.approx(min(router._prior_weight * modifiers["idle"], cap))
    assert accel == pytest.approx(min(router._prior_weight * modifiers["transient_acceleration"], cap))
    assert idle != pytest.approx(accel)
    assert idle <= cap and accel <= cap


def test_modified_boost_is_capped(monkeypatch: pytest.MonkeyPatch) -> None:
    """Guard. Kills: the ``max_symptom_prior_weight`` cap dropped from the modified boost."""
    router = FaultAtlasRouter(PowerLossAnalytics())
    entry = router._prior_table["running_rough"]
    _install_shim(monkeypatch, entry["family"])
    cap = router._prior_weight * entry["modifiers"]["idle"]
    monkeypatch.setattr(router, "_max_symptom_prior_weight", cap)
    assert _boost(router, "running_rough", "transient_acceleration") == pytest.approx(cap)


def test_absent_load_state_keeps_base_weight(monkeypatch: pytest.MonkeyPatch) -> None:
    """Guard. An absent ``load_state`` applies the unmodified prior weight (no fabricated context)."""
    router = FaultAtlasRouter(PowerLossAnalytics())
    entry = router._prior_table["running_rough"]
    _install_shim(monkeypatch, entry["family"])
    assert _boost(router, "running_rough", None) == pytest.approx(router._prior_weight)
