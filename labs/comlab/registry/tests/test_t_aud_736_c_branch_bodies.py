"""T-AUD-736 (F-P4-7): cover the four previously unexecuted C-branch bodies of ``_score_rule``.

Baseline ``F-P4-7.py tests registry/tests`` executed 17 of 21 C-branch bodies in
``labs/comlab/registry/integration_shim.py`` ``_score_rule``, leaving four reachable bodies dead:
- ``if@1070``: C3 ``CONTROL_REFERENCE_FAULT`` prunes ``SF-001`` / ``SF-002`` when ``not c6_decisive``.
- ``if@1082``: C5/C4 concurrent decisive arbitration (``c5_active_decisive and c4_active_decisive``).
- ``if@1083``: ``c4_state == C4SignalState.LEAK`` overrides C5 (direct gas/O2 wins over trim pattern).
- ``if@1086``: ``c4_state == C4SignalState.PERSIST_BIAS`` yields to C5 (better-grounded lean wins).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

# C3 CONTROL_REFERENCE_FAULT: DLC signal-ground drop > 0.20 V (integration_shim._control_plausibility_state).
_C3_GROUND_DROP = {"dlc_signal_ground_drop_v": 0.25}

# C5 VACUUM_LEAK_TRIM_PATTERN: tft_idle >= 15, tft_2500 <= 10, (tft_idle - tft_2500) >= 15 (_lean_root_cause_state).
_C5_VACUUM_LEAK = {
    "stft_idle_pct": 10.0,
    "ltft_idle_pct": 10.0,
    "stft_2500_pct": 0.0,
    "ltft_2500_pct": 2.0,
}

# C5 FUEL_DELIVERY_SHORTFALL: wideband_lambda_wot > 1.05 and pressure < 0.75 * desired (_lean_root_cause_state).
_C5_FUEL_SHORTFALL = {
    "wideband_lambda_wot": 1.12,
    "fuel_rail_pressure_load_kpa": 200.0,
    "fuel_rail_pressure_desired_load_kpa": 400.0,
}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict[str, float], dtcs: tuple[str, ...] = ()) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


def test_c3_prunes_sf001_and_sf002_when_c6_not_decisive(rules) -> None:
    """if@1070: C3 reference fault prunes SF-001/SF-002 when C6 is not decisive."""
    # Guard: SF-001 and SF-002 fire via their own DEFINITIVE lambda_perception_delta rows when C3 is absent.
    sf001_own = {"lambda_perception_delta": -0.10}
    sf002_own = {"lambda_perception_delta": 0.10}
    assert _score_rule(rules["SF-001"], _obs(sf001_own)) is not None
    assert _score_rule(rules["SF-002"], _obs(sf002_own)) is not None

    # Under C3 without decisive C6, both sensor-fault rules are pruned.
    assert _score_rule(rules["SF-001"], _obs({**sf001_own, **_C3_GROUND_DROP})) is None
    assert _score_rule(rules["SF-002"], _obs({**sf002_own, **_C3_GROUND_DROP})) is None


def test_c4_leak_overrides_c5_when_both_decisive(rules) -> None:
    """if@1082 + if@1083: C4 LEAK (tailpipe O2 > 2.5 %) wins over C5 indirect trim pattern."""
    obs = _obs({**_C5_VACUUM_LEAK, "tailpipe_o2_elevation_pct": 3.5})
    # C4 LEAK clears c5_active_decisive: EL-001 gets override boost (base_weight 0.851 + 0.10), LC-001 is pruned.
    assert _score_rule(rules["EL-001"], obs) == pytest.approx(0.951)
    assert _score_rule(rules["LC-001"], obs) is None


def test_c4_persist_bias_yields_to_c5_when_both_decisive(rules) -> None:
    """if@1082 + if@1086: C5 fuel-delivery shortfall wins over C4 PERSIST_BIAS (propane shift > -15 %)."""
    obs = _obs({**_C5_FUEL_SHORTFALL, "propane_trim_shift_pct": -5.0})
    # C5 clears c4_active_decisive: LC-001 gets override boost (base_weight 0.85 + 0.10), SF-001 is pruned.
    assert _score_rule(rules["LC-001"], obs) == pytest.approx(0.95)
    assert _score_rule(rules["SF-001"], obs) is None


def test_c5_and_c4_persist_lean_concordant_keeps_c5_boost(rules) -> None:
    """if@1082 (else): C5 fuel-delivery shortfall and C4 PERSIST_LEAN (propane shift <= -15 %) are concordant."""
    obs = _obs({**_C5_FUEL_SHORTFALL, "propane_trim_shift_pct": -20.0})
    # Both stay active; C5 boosts LC-001 (0.85 + 0.10) and suppresses EL-001 and SF-001.
    assert _score_rule(rules["LC-001"], obs) == pytest.approx(0.95)
    assert _score_rule(rules["EL-001"], obs) is None
    assert _score_rule(rules["SF-001"], obs) is None
