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

# C4 PERSIST_BIAS: measured propane shift > -15 %, CO2 >= 12 % (no leak); downstream O2 is not gated (T-AUD-327).
_C4_BIAS = {"downstream_o2_v": 0.8, "propane_trim_shift_pct": 0.0, "co2_idle_pct": 14.0}
# C4 PERSIST_LEAN: measured propane shift <= -15 %, CO2 >= 12 % (no leak); downstream O2 is not gated (T-AUD-327).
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


# Correction 1 (second review F1): the C9 branch (NF-001/NF-002) and the any_match strategy (NF-002, VL-002).
_C9_HEALTHY = {
    "readiness_supported_complete_bool": 1.0, "stored_dtc_count": 0, "pending_dtc_count": 0,
    "permanent_dtc_count": 0, "mode06_min_margin_pct": 20.0, "warmup_cycles_since_clear": 10,
    "miles_since_clear": 500.0, "stft_idle_pct": 0.0, "ltft_idle_pct": 0.0, "stft_2500_pct": 0.0, "ltft_2500_pct": 0.0,
}
_C9_CLEAN = {**_C9_HEALTHY, **{"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}}  # T-AUD-1130: C9 confirms NF-001 only on clean gas
# C5 VACUUM_LEAK_TRIM_PATTERN: idle trim sum >= 15, 2500 rpm sum <= 10, gap >= 15.
_C5_VACUUM = {"stft_idle_pct": 10.0, "ltft_idle_pct": 10.0, "stft_2500_pct": 2.0, "ltft_2500_pct": 2.0}


@pytest.mark.parametrize(
    ("pids", "rule_id", "dtcs", "fires"),
    [
        (_C9_HEALTHY, "NF-002", [], False),        # NEW: "false lean DTC" fired with no P0171 (any_match GATING)
        (_C9_HEALTHY, "NF-002", ["P0171"], False),  # T-AUD-792: a confirmed DTC blocks the C9 override; NF-002 still fires on its own rows
        (_C9_HEALTHY, "NF-001", ["P0172"], False),  # NEW: "no-DTC acceptance" fired with P0172 (none_present GATING)
        (_C9_CLEAN, "NF-001", [], True),
        (_C5_VACUUM, "VL-002", [], False),          # NEW: "DTC-driven vacuum leak" fired with no P0171/P0174
        (_C5_VACUUM, "VL-002", ["P0174"], True),
    ],
)
def test_c9_and_c5_overrides_honour_dtc_gating(rules, pids, rule_id, dtcs, fires) -> None:
    assert (_score_rule(rules[rule_id], _obs(pids, dtcs)) is not None) is fires
