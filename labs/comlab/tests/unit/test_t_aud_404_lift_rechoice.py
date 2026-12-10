"""T-AUD-404: a rule the routing-tag lift raises strictly above the shim's winner becomes the verdict.

The pure tests drive ``_rechoice_rule_id``; the route test drives the real shim builder with the scoring functions
patched, as ``test_t_aud_364_router_ceiling.py`` does.
"""

from __future__ import annotations

from typing import Any

import pytest

import comlab.core.fault_atlas_router as far
from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter

from .test_t_aud_364_router_ceiling import _discriminator_entry, _install_shim, _other_family, _rule, _sanitized

_FAULT = {"is_fault_detected": True, "fault_code": "ZZ-001"}


def _scored(*rules: tuple[str, float]) -> list[dict[str, Any]]:
    return [{"rule_id": rule_id, "score": score} for rule_id, score in rules]


def test_lifted_top_above_named_is_rechosen() -> None:
    scored = _scored(("ZZ-002", 0.85), ("ZZ-001", 0.80))
    assert far._rechoice_rule_id(scored, _FAULT, {"ZZ-002": 0.75, "ZZ-001": 0.80}) == "ZZ-002"


def test_tie_keeps_verdict() -> None:
    """Kills: ``>`` made ``>=``."""
    scored = _scored(("ZZ-002", 0.80), ("ZZ-001", 0.80))
    assert far._rechoice_rule_id(scored, _FAULT, {"ZZ-002": 0.70, "ZZ-001": 0.80}) is None


def test_top_not_lifted_keeps_verdict() -> None:
    """Kills: check (a) dropped (a rule raised by another step, not the lift)."""
    scored = _scored(("ZZ-002", 0.90), ("ZZ-001", 0.80))
    assert far._rechoice_rule_id(scored, _FAULT, {"ZZ-002": 0.90, "ZZ-001": 0.80}) is None


def test_named_rule_on_top_keeps_verdict() -> None:
    scored = _scored(("ZZ-001", 0.90), ("ZZ-002", 0.85))
    assert far._rechoice_rule_id(scored, _FAULT, {"ZZ-001": 0.80, "ZZ-002": 0.75}) is None


def test_no_fault_verdict_never_rechosen() -> None:
    """Kills: the no-fault guard dropped."""
    scored = _scored(("ZZ-002", 0.85), ("ZZ-001", 0.80))
    verdict = {"is_fault_detected": False, "fault_code": "ZZ-001"}
    assert far._rechoice_rule_id(scored, verdict, {"ZZ-002": 0.75, "ZZ-001": 0.80}) is None


def test_named_rule_absent_keeps_verdict() -> None:
    scored = _scored(("ZZ-002", 0.85), ("ZZ-003", 0.80))
    assert far._rechoice_rule_id(scored, _FAULT, {"ZZ-002": 0.75, "ZZ-003": 0.80}) is None


def test_empty_list_keeps_verdict() -> None:
    assert far._rechoice_rule_id([], _FAULT, {}) is None


def test_route_names_lifted_runner_up(monkeypatch: pytest.MonkeyPatch) -> None:
    """The lift raises the runner-up from 0.75 to 0.85, above the 0.80 winner. Kills: re-choice dropped."""
    router = FaultAtlasRouter(PowerLossAnalytics())
    tag, lifted_family = _discriminator_entry(router)
    winner_family = _other_family(lifted_family)
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), 0.80, 0.80),
            (_rule("ZZ-002", lifted_family, 0.5, None), 0.75, 0.75),
        ],
    )
    out = router.route(_sanitized(routing_tags=[tag]))
    verdict = out.diagnostic_verdict
    assert verdict.fault_code == "ZZ-002"
    assert verdict.fault_family == lifted_family
    assert verdict.confidence_score == pytest.approx(0.75 + router._discriminator_weight)
