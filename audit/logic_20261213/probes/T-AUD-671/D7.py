"""Probe D7: margin abstention breaks on first raw-score non-winner rule, missing higher reported score."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

import registry.integration_shim as shim  # noqa: E402
from comlab.analytics.power_loss_analytics import PowerLossAnalytics  # noqa: E402
from comlab.core.fault_atlas_router import FaultAtlasRouter  # noqa: E402
from registry.schema_v2 import FaultFamily, Rule  # noqa: E402


def main() -> int:
    r_a = Rule(
        rule_id="LC-001",
        fault_family=FaultFamily.LEAN_CONDITION,
        description="winner",
        base_weight=0.5,
        competition_group="lean_condition",
        confidence_ceiling=0.90,
        passes_cases=["T"],
    )
    r_b = Rule(
        rule_id="MF-001",
        fault_family=FaultFamily.MISFIRE,
        description="capped runner-up",
        base_weight=0.5,
        competition_group="misfire",
        confidence_ceiling=0.80,
        passes_cases=["T"],
    )
    r_c = Rule(
        rule_id="EL-001",
        fault_family=FaultFamily.EXHAUST_LEAK,
        description="uncapped close runner-up",
        base_weight=0.5,
        competition_group="exhaust_leak",
        confidence_ceiling=None,
        passes_cases=["T"],
    )

    fake_router = shim.RegistryV2Router.__new__(shim.RegistryV2Router)
    fake_router._rules = [r_a, r_b, r_c]
    raw_map = {"LC-001": 0.90, "MF-001": 0.80, "EL-001": 0.885}
    lift_map = {"LC-001": 0.90, "MF-001": 0.89, "EL-001": 0.885}

    orig_router = shim._DEFAULT_ROUTER
    orig_obs = shim._build_observation
    orig_raw = shim._score_rule_raw
    orig_sc = shim._score_rule
    try:
        shim._DEFAULT_ROUTER = fake_router
        shim._build_observation = lambda _p: shim._Observation()
        shim._score_rule_raw = lambda rule, _obs: raw_map[rule.rule_id]
        shim._score_rule = lambda rule, _obs: lift_map[rule.rule_id]
        router = FaultAtlasRouter(PowerLossAnalytics())
        out = router.route({"symptom_dna": {}})
    finally:
        shim._DEFAULT_ROUTER = orig_router
        shim._build_observation = orig_obs
        shim._score_rule_raw = orig_raw
        shim._score_rule = orig_sc

    v = out.diagnostic_verdict
    sibs = [(s.fault_id, s.confidence_score) for s in v.differential_siblings]
    if v.abstained is False and sibs == [("MF-001", 0.8), ("EL-001", 0.885)]:
        print(
            f"REPRO D7 abstained={v.abstained} sibs={sibs} "
            "vs abstained=True (margin 0.90-0.885=0.015<=0.02) and descending sibling order"
        )
        return 0
    print(f"NOREPRO D7 abstained={v.abstained} sibs={sibs}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
