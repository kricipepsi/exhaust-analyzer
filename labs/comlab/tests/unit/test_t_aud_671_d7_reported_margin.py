"""T-AUD-820 (logic defect T-AUD-671 D7): margin abstention and sibling order use the reported (capped) score.

Drives ``route()`` over a patched shim, as ``test_t_aud_671_d4_nofault_margin.py`` does. The runner-up by ranking
score (MF-001, lifted to 0.89) is capped at 0.80; the next rule (EL-001, 0.885, uncapped) is the highest reported rival.
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter

from .test_t_aud_364_router_ceiling import _install_shim, _rule, _sanitized


def _route(monkeypatch: pytest.MonkeyPatch):  # noqa: ANN202
    router = FaultAtlasRouter(PowerLossAnalytics())
    _install_shim(
        monkeypatch,
        [
            (_rule("LC-001", "lean_condition", 0.5, 0.90), 0.90, 0.90),
            (_rule("MF-001", "misfire", 0.5, 0.80), 0.80, 0.89),
            (_rule("EL-001", "exhaust_leak", 0.5, None), 0.885, 0.885),
        ],
    )
    return router.route(_sanitized()).diagnostic_verdict


def test_reported_runner_up_within_margin_abstains(monkeypatch: pytest.MonkeyPatch) -> None:
    """R3(a): 0.90 - 0.885 is within the margin. Kills: the rival picked by ranking score (MF-001, reported 0.80)."""
    verdict = _route(monkeypatch)
    assert verdict.fault_code == "LC-001"
    assert verdict.confidence_score == pytest.approx(0.90)
    assert verdict.abstained is True
    assert verdict.abstain_reason == "margin"


def test_siblings_in_descending_reported_order(monkeypatch: pytest.MonkeyPatch) -> None:
    """R3(b). Kills: siblings ordered by ranking score (MF-001 at 0.89 before EL-001)."""
    sibs = [(s.fault_id, s.confidence_score) for s in _route(monkeypatch).differential_siblings]
    assert [fid for fid, _ in sibs] == ["EL-001", "MF-001"]
    assert [score for _, score in sibs] == pytest.approx([0.885, 0.80])


def test_capped_rival_outside_margin_does_not_abstain(monkeypatch: pytest.MonkeyPatch) -> None:
    """R3(a) mutant guard (Cowork, Codex second review): the only rival ranks at 0.89 but reports 0.80.

    Kills: the margin taken over raw ranking scores (0.90 - 0.89 would abstain).
    """
    router = FaultAtlasRouter(PowerLossAnalytics())
    _install_shim(
        monkeypatch,
        [
            (_rule("LC-001", "lean_condition", 0.5, 0.90), 0.90, 0.90),
            (_rule("MF-001", "misfire", 0.5, 0.80), 0.80, 0.89),
        ],
    )
    verdict = router.route(_sanitized()).diagnostic_verdict
    assert verdict.fault_code == "LC-001"
    assert verdict.abstained is False
