"""T-AUD-739: COMLab router guard tests for F-P4-2 (unmapped routing tag neutral) and F-P4-6 (lift-site cap at 1.0).

Drives ``FaultAtlasRouter.route()`` over the real shim builder with fixed scores, following
``test_t_aud_364_router_ceiling.py`` and ``test_t_aud_404_lift_rechoice.py``.
"""

from __future__ import annotations

from typing import Any

import pytest

import registry.integration_shim as shim
from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter

from .test_t_aud_364_router_ceiling import (
    _discriminator_entry,
    _install_shim,
    _other_family,
    _rule,
    _sanitized,
)


def _capture_scored_rules(monkeypatch: pytest.MonkeyPatch) -> list[list[dict[str, Any]]]:
    """Wrap ``shim.route_case_with_diagnostics`` to capture the ``scored_rules`` list mutated by ``route()``."""
    orig = shim.route_case_with_diagnostics
    captured: list[list[dict[str, Any]]] = []

    def _wrapped(sanitized: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        out, diag = orig(sanitized)
        captured.append(diag["scored_rules"])
        return out, diag

    monkeypatch.setattr(shim, "route_case_with_diagnostics", _wrapped)
    return captured


def test_unmapped_routing_tag_is_neutral(monkeypatch: pytest.MonkeyPatch) -> None:
    """F-P4-2: an unmapped routing tag leaves scored candidates equal to the same request without the tag.

    Kills: unmapped-tag guard dropped in ``_discriminator_families``.
    """
    router = FaultAtlasRouter(PowerLossAnalytics())
    unmapped_tag = "INJECTOR_HISTORY"
    assert unmapped_tag not in router._discriminator_table

    _, mapped_family = _discriminator_entry(router)
    other_family = _other_family(mapped_family)
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", mapped_family, 0.5, None), 0.85, 0.85),
            (_rule("ZZ-002", other_family, 0.5, None), 0.78, 0.78),
        ],
    )
    captured = _capture_scored_rules(monkeypatch)

    out_without = router.route(_sanitized(routing_tags=[]))
    out_with = router.route(_sanitized(routing_tags=[unmapped_tag]))

    assert len(captured) == 2
    assert captured[1] == captured[0]
    assert out_with.diagnostic_verdict.fault_code == out_without.diagnostic_verdict.fault_code
    assert out_with.diagnostic_verdict.confidence_score == pytest.approx(
        out_without.diagnostic_verdict.confidence_score
    )


def test_discriminator_lift_caps_score_at_one(monkeypatch: pytest.MonkeyPatch) -> None:
    """F-P4-6: a routing-tag lift that would exceed 1.0 caps the lifted score at 1.0 at the lift site.

    Kills: lift-site cap raised from 1.0 to 5.0 in ``FaultAtlasRouter.route()``.
    """
    router = FaultAtlasRouter(PowerLossAnalytics())
    tag, lifted_family = _discriminator_entry(router)
    assert router._discriminator_weight > 0.0
    pre_score = 0.95
    assert pre_score + router._discriminator_weight > 1.0

    _install_shim(
        monkeypatch,
        [(_rule("ZZ-001", lifted_family, 0.5, None), pre_score, pre_score)],
    )
    captured = _capture_scored_rules(monkeypatch)

    router.route(_sanitized(routing_tags=[tag]))

    assert len(captured) == 1
    assert len(captured[0]) == 1
    assert captured[0][0]["score"] == 1.0


def test_discriminator_lift_cap_does_not_outrank_one_point_zero_winner(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """F-P4-6: a runner-up lifted past 1.0 caps at 1.0 and ties rather than rechoosing over a 1.0 winner.

    Kills: lift-site cap raised from 1.0 to 5.0 (runner-up becomes 1.05 > 1.0 and replaces the winner).
    """
    router = FaultAtlasRouter(PowerLossAnalytics())
    tag, lifted_family = _discriminator_entry(router)
    winner_family = _other_family(lifted_family)
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), 1.0, 1.0),
            (_rule("ZZ-002", lifted_family, 0.5, None), 0.95, 0.95),
        ],
    )
    captured = _capture_scored_rules(monkeypatch)

    out = router.route(_sanitized(routing_tags=[tag]))

    lifted = next(r for r in captured[0] if r["rule_id"] == "ZZ-002")
    assert lifted["score"] == 1.0
    assert out.diagnostic_verdict.fault_code == "ZZ-001"
