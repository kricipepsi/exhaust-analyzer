"""T-AUD-789 (logic defect T-AUD-671 D4): margin abstention and differential siblings apply to a no-fault winner.

Drives ``route()`` over a patched shim with a fixed rule list (NF winner, a fault rule close behind), as
``test_t_aud_404_lift_rechoice.py`` does; ``era3_014`` no longer reaches NF-001 after T-AUD-792.
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import ABSTAIN_MARGIN, FaultAtlasRouter

from .test_t_aud_364_router_ceiling import _install_shim, _rule, _sanitized

_NF = 0.93


def _route(monkeypatch: pytest.MonkeyPatch, fault_score: float):  # noqa: ANN202
    router = FaultAtlasRouter(PowerLossAnalytics())
    _install_shim(
        monkeypatch,
        [
            (_rule("NF-001", "no_fault", 0.5, None), _NF, _NF),
            (_rule("CT-007", "cam_timing", 0.5, None), fault_score, fault_score),
        ],
    )
    return router.route(_sanitized()).diagnostic_verdict


def test_nofault_within_margin_abstains_with_siblings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Kills: the no-fault margin branch or the sibling emission removed."""
    verdict = _route(monkeypatch, _NF - ABSTAIN_MARGIN / 2)
    assert verdict.fault_code == "NF-001"
    assert verdict.is_fault_detected is False
    assert verdict.abstained is True
    assert verdict.abstain_reason == "margin"
    assert [s.fault_id for s in verdict.differential_siblings] == ["CT-007"]


def test_nofault_clear_lead_stays_confirmed(monkeypatch: pytest.MonkeyPatch) -> None:
    """PIN: a fault rule well below the no-fault winner leaves it unabstained, with no siblings."""
    verdict = _route(monkeypatch, _NF - 0.20)
    assert verdict.fault_code == "NF-001"
    assert verdict.abstained is False
    assert verdict.abstain_reason is None
    assert not verdict.differential_siblings
