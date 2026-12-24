"""T-AUD-1093: a car without a catalyst gets no catalyst-failure (CF-*) rule, as winner or as sibling.

A de-cat car with NOx 300 ppm scored CF-001 0.951: the router never read ``has_catalyst``.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import copy

import pytest
from registry import integration_shim as shim
from test_composition import _WIDEBAND_RAW

from wired.composition import diagnose

_GASES = [  # each gives CF-001 on a car with a catalyst
    {"hc": 160, "co": 0.8, "co2": 14.0, "o2": 0.6, "nox": 300},
    {"hc": 25, "co": 0.2, "co2": 15.5, "o2": 0.1, "nox": 250},
]


def _ids(gas: dict, de_cat: bool) -> list[str]:
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw["gas"].update(gas, **{f"{k}_high": v for k, v in gas.items()}, lambda_measured=1.0, lambda_2500=1.0)
    trims = ("shrtft1", "longft1", "stft_idle_pct", "ltft_idle_pct", "stft_2500_pct", "ltft_2500_pct")
    raw["obd"].update(dict.fromkeys(trims, 0.0), pid_wideband_equivalence_ratio=1.0)
    raw.setdefault("overrides", {})["de_cat"] = de_cat
    v = diagnose(raw).diagnostic_verdict
    return [v.fault_code] + [s.fault_id for s in v.differential_siblings]


@pytest.mark.parametrize("gas", _GASES)
def test_de_cat_car_gets_no_catalyst_fault(gas) -> None:
    """NEW: with the de-cat override no CF-* rule is offered; PIN: the same gas on a catalyst car offers one."""
    assert not [i for i in _ids(gas, True) if i.startswith("CF-")]
    assert _ids(gas, False)[0] == "CF-001"


def test_router_prunes_the_whole_family_only_on_a_sent_false() -> None:
    """NEW: False prunes every catalyst rule and no other; True and an absent value prune none."""
    router = shim.RegistryV2Router()
    family = {r.rule_id for r in router.rules if r.fault_family is shim.FaultFamily.CATALYST_FAILURE}

    def gated(meta: dict) -> set[str]:
        _out, diag = router.route_case_with_diagnostics({"metadata": meta})
        return {
            p["rule_id"]
            for p in diag["pruned_rules"]
            if (p["prune_reason"], p["failed_gating_key"]) == ("hardware_gate", "has_catalyst:false")
        }

    assert family and gated({"has_catalyst": False}) == family
    assert gated({"has_catalyst": True}) == gated({}) == gated({"has_catalyst": None}) == set()
