"""T-AUD-788 (logic defect T-AUD-671 D3): a rule the symptom prior lifts strictly above the verdict becomes the verdict.

Drives the real router over a patched shim, as ``test_t_aud_404_lift_rechoice.py`` does. Prior weight is read from
the loaded prior table, so no number is restated here.
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter

from .test_t_aud_364_router_ceiling import _install_shim, _other_family, _prior_entry, _rule, _sanitized


def _router_and_families() -> tuple[FaultAtlasRouter, str, str, str]:
    router = FaultAtlasRouter(PowerLossAnalytics())
    symptom, prior_family = _prior_entry(router)
    return router, symptom, prior_family, _other_family(prior_family)


def test_prior_lifted_runner_up_becomes_verdict(monkeypatch: pytest.MonkeyPatch) -> None:
    """The prior raises the runner-up above the 0.80 winner. Kills: capture left after the prior (no re-choice)."""
    router, symptom, prior_family, winner_family = _router_and_families()
    w = router._prior_weight
    assert w > 0.0
    runner_up = 0.80 - w / 2  # below the winner before the prior, above it after
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), 0.80, 0.80),
            (_rule("ZZ-002", prior_family, 0.5, None), runner_up, runner_up),
        ],
    )
    verdict = router.route(_sanitized(symptom=symptom)).diagnostic_verdict
    assert verdict.fault_code == "ZZ-002"
    assert verdict.fault_family == prior_family
    # Margin not negative: no sibling outscores the verdict.
    for sib in verdict.differential_siblings or []:
        if sib.confidence_score is not None:
            assert sib.confidence_score <= verdict.confidence_score


def test_no_symptom_keeps_shim_verdict(monkeypatch: pytest.MonkeyPatch) -> None:
    """PIN: with no csv symptom the prior does not run and the shim's winner stays."""
    router, _symptom, prior_family, winner_family = _router_and_families()
    runner_up = 0.80 - router._prior_weight / 2
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), 0.80, 0.80),
            (_rule("ZZ-002", prior_family, 0.5, None), runner_up, runner_up),
        ],
    )
    assert router.route(_sanitized()).diagnostic_verdict.fault_code == "ZZ-001"


def test_prior_lift_to_tie_keeps_verdict(monkeypatch: pytest.MonkeyPatch) -> None:
    """PIN: a prior that lifts the runner-up only to a tie keeps the verdict (max() and the stable sort keep ZZ-001 first)."""
    router, symptom, prior_family, winner_family = _router_and_families()
    runner_up = 0.70
    winner = runner_up + router._prior_weight  # the same float sum the prior computes, so an exact tie
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", winner_family, 0.5, None), winner, winner),
            (_rule("ZZ-002", prior_family, 0.5, None), runner_up, runner_up),
        ],
    )
    assert router.route(_sanitized(symptom=symptom)).diagnostic_verdict.fault_code == "ZZ-001"
