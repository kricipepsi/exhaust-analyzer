"""T-AUD-1226: the complaint text lifts no fault family; the same evidence gives the same verdict with and without it.

Drives the real router over a patched shim, as ``test_t_aud_364_router_ceiling.py`` does.
Tags: NEW fails on the base (the symptom prior lifts the misfire rule over the winner); PIN passes on the base and after.
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter

from .test_t_aud_364_router_ceiling import _install_shim, _other_family, _rule, _sanitized

_LIFTED_FAMILY = "misfire"  # the family the removed prior mapped "running_rough" to


def _verdict(monkeypatch: pytest.MonkeyPatch, symptom: str | None):
    router = FaultAtlasRouter(PowerLossAnalytics())
    _install_shim(
        monkeypatch,
        [
            (_rule("ZZ-001", _other_family(_LIFTED_FAMILY), 0.5, None), 0.80, 0.80),
            (_rule("ZZ-002", _LIFTED_FAMILY, 0.5, None), 0.75, 0.75),
        ],
    )
    sanitized = _sanitized(symptom=symptom) if symptom is not None else _sanitized()
    return router.route(sanitized).diagnostic_verdict


@pytest.mark.parametrize("symptom", ["running_rough", "hard_start_cold"])
def test_symptom_does_not_change_the_verdict(monkeypatch: pytest.MonkeyPatch, symptom: str) -> None:
    """NEW for running_rough (base: ZZ-002 lifted to the verdict); hard_start_cold maps to another family (PIN)."""
    verdict = _verdict(monkeypatch, symptom)
    assert verdict.fault_code == "ZZ-001"
    assert verdict.confidence_score == pytest.approx(0.80)


def test_no_symptom_keeps_the_verdict(monkeypatch: pytest.MonkeyPatch) -> None:
    """PIN: no complaint, the shim's verdict."""
    verdict = _verdict(monkeypatch, None)
    assert verdict.fault_code == "ZZ-001"
    assert verdict.confidence_score == pytest.approx(0.80)
