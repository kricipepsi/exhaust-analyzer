"""T-AUD-110: a C2-C9 override never fires a rule whose GATING DTC row fails.

The override branches boosted ``rule.base_weight`` whenever the rule's own score was None, also when a GATING row
had failed. So under C4 PERSIST_BIAS, SF-001/SF-002 fired with the O2 circuit DTC that excludes them (T-AUD-108),
and under C9 health confirmation NF-002 ("false lean DTC") fired with no P0171. Ruling: DTC GATING rows are hard
exclusions and hold under every override; chemistry and OBD GATING rows stay overridable (the full-GATING
alternative lost 10 of 314 corpus family verdicts).
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

# C4 PERSIST_BIAS: downstream O2 > 0.7 V, propane shift > -15 %, CO2 >= 12 % (no leak).
_C4_BIAS = {"downstream_o2_v": 0.8, "propane_trim_shift_pct": 0.0, "co2_idle_pct": 14.0}
# C4 PERSIST_LEAN: downstream O2 <= 0.4 V, propane shift <= -15 %, CO2 >= 12 %.
_C4_LEAN = {"downstream_o2_v": 0.2, "propane_trim_shift_pct": -20.0, "co2_idle_pct": 14.0}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=()) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


@pytest.mark.parametrize(("rule_id", "dtc"), [("SF-001", "P0131"), ("SF-001", "P0132"), ("SF-002", "P0131"),
                                              ("SF-002", "P0132")])
def test_c4_bias_does_not_fire_rule_excluded_by_circuit_dtc(rules, rule_id, dtc) -> None:
    """NEW: the C4 PERSIST_BIAS boost fired SF-001/SF-002 past their none_present P0131/P0132 GATING row."""
    assert _score_rule(rules[rule_id], _obs(_C4_BIAS, [dtc])) is None


@pytest.mark.parametrize("rule_id", ["SF-001", "SF-002"])
def test_c4_bias_still_boosts_without_circuit_dtc(rules, rule_id) -> None:
    """The boost itself is unchanged: base_weight + 0.10 when the rule's own rows do not fire."""
    rule = rules[rule_id]
    assert _score_rule(rule, _obs(_C4_BIAS)) == pytest.approx(min(rule.base_weight + 0.10, 1.0))


def test_chemistry_gating_stays_overridable(rules) -> None:
    """Ruling: LC-001/LC-002 GATING chemistry is absent here, and the C4 PERSIST_LEAN boost still fires them."""
    for rule_id in ("LC-001", "LC-002"):
        assert _score_rule(rules[rule_id], _obs(_C4_LEAN)) is not None


@pytest.mark.parametrize(("rule_id", "dtcs", "fires"), [("EL-001", [], True), ("LC-001", [], True)])
def test_other_overrides_unchanged(rules, rule_id, dtcs, fires) -> None:
    """Rules with no DTC GATING row keep the override result they had (C4 LEAK boosts EL-001; LEAN boosts LC-001)."""
    pids = {"co2_idle_pct": 10.0} if rule_id == "EL-001" else _C4_LEAN
    assert (_score_rule(rules[rule_id], _obs(pids, dtcs)) is not None) is fires
