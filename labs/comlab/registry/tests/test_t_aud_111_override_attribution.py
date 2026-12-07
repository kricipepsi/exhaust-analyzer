"""T-AUD-111: a rule that a C2-C9 override suppresses is attributed in pruned_rules.

`_prune_attribution` is the complement of `_score_rule_raw`, not of the override layer, so a rule that fires on its
own rows but that an override branch returns None for appeared in neither scored_rules nor pruned_rules (15 probe
payloads; e.g. EL-001 under C5 vacuum pattern with EXHAUST_AIR_LEAK chemistry).
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_C4_BIAS = {"downstream_o2_v": 0.8, "propane_trim_shift_pct": 0.0, "co2_idle_pct": 14.0}
_C5_VACUUM = {"stft_idle_pct": 10.0, "ltft_idle_pct": 10.0, "stft_2500_pct": 2.0, "ltft_2500_pct": 2.0}


@pytest.fixture(scope="module")
def router():
    return RegistryV2Router()


def _diagnose(router, pids, chemistry):
    payload = {"obd_live_data": dict(pids), "dtc_lab_output": {"confirmed_dtcs": []},
               "gas_lab_output": {"chemical_state": chemistry}}
    return router.route_case_with_diagnostics(payload)[1]


@pytest.mark.parametrize(
    ("pids", "chemistry", "rule_id"),
    [
        (_C5_VACUUM, "EXHAUST_AIR_LEAK", "EL-001"),   # C5 suppresses discordant C4 rules
        (_C4_BIAS, "LEAN_MIXTURE", "LC-001"),          # C4 PERSIST_BIAS suppresses lean rules
        (_C5_VACUUM, "RICH_MIXTURE", "RM-001"),        # C2 NORMAL suppresses rich rules
    ],
)
def test_override_suppressed_rule_is_attributed(router, pids, chemistry, rule_id) -> None:
    """NEW: the suppressed rule was in neither list."""
    d = _diagnose(router, pids, chemistry)
    entry = [p for p in d["pruned_rules"] if p["rule_id"] == rule_id]
    assert entry == [{"rule_id": rule_id, "prune_reason": "override", "failed_gating_key": "signal_pack_precedence"}]


@pytest.mark.parametrize("pids", [_C4_BIAS, _C5_VACUUM, {}])
@pytest.mark.parametrize("chemistry", ["EXHAUST_AIR_LEAK", "LEAN_MIXTURE", "RICH_MIXTURE", "NORMAL_OPERATION"])
def test_scored_and_pruned_cover_every_rule_once(router, pids, chemistry) -> None:
    """Every rule is in exactly one of scored_rules and pruned_rules."""
    d = _diagnose(router, pids, chemistry)
    ids = [r["rule_id"] for r in d["scored_rules"]] + [p["rule_id"] for p in d["pruned_rules"]]
    loaded = router.rules() if callable(router.rules) else router.rules
    assert sorted(ids) == sorted(r.rule_id for r in loaded)
