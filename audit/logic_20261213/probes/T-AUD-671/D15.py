"""Probe D15: FaultAtlasRouter loads _max_symptom_prior_weight, modifiers, and _taxonomy_backbone but never reads them."""

from __future__ import annotations

import logging
import sys
from types import SimpleNamespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

import registry.integration_shim as shim  # noqa: E402
from comlab.analytics.power_loss_analytics import PowerLossAnalytics  # noqa: E402
from comlab.core.fault_atlas_router import FaultAtlasRouter  # noqa: E402
from registry.schema_v2 import FaultFamily, Rule  # noqa: E402


def main() -> int:
    # Drive an uncapped misfire rule (0.75) under load_state='idle' (modifier 1.0)
    # vs 'transient_acceleration' (modifier 1.5 in symptom_prior.yaml)
    rule = Rule(
        rule_id="MF-001",
        fault_family=FaultFamily.MISFIRE,
        description="misfire",
        base_weight=0.5,
        competition_group="misfire",
        confidence_ceiling=None,
        passes_cases=["T"],
    )
    fake_router = shim.RegistryV2Router.__new__(shim.RegistryV2Router)
    fake_router._rules = [rule]

    orig_router = shim._DEFAULT_ROUTER
    orig_obs = shim._build_observation
    orig_raw = shim._score_rule_raw
    orig_sc = shim._score_rule
    try:
        shim._DEFAULT_ROUTER = fake_router
        shim._build_observation = lambda _p: shim._Observation()
        shim._score_rule_raw = lambda _r, _o: 0.75
        shim._score_rule = lambda _r, _o: 0.75
        router = FaultAtlasRouter(PowerLossAnalytics())

        req_idle = SimpleNamespace(
            symptom_dna={
                "_csv_primary_symptom": "running_rough",
                "environmental_conditions": {"load_state": "idle"},
            },
            dtc_lab_output=None,
        )
        req_accel = SimpleNamespace(
            symptom_dna={
                "_csv_primary_symptom": "running_rough",
                "environmental_conditions": {"load_state": "transient_acceleration"},
            },
            dtc_lab_output=None,
        )
        score_idle = router.route({"request": req_idle}).diagnostic_verdict.confidence_score
        score_accel = router.route({"request": req_accel}).diagnostic_verdict.confidence_score
    finally:
        shim._DEFAULT_ROUTER = orig_router
        shim._build_observation = orig_obs
        shim._score_rule_raw = orig_raw
        shim._score_rule = orig_sc

    route_src = (ROOT / "labs/comlab/comlab/core/fault_atlas_router.py").read_text(encoding="utf-8")
    route_body = route_src.split("def route(", 1)[1]
    unused_attrs = (
        "_max_symptom_prior_weight" not in route_body
        and "_taxonomy_backbone" not in route_body
    )

    if unused_attrs and score_idle == score_accel:
        print(
            f"REPRO D15 score_idle={score_idle:.2f} == score_accel={score_accel:.2f} "
            "and _max_symptom_prior_weight/_taxonomy_backbone unread in route() "
            "vs load_state modifiers applied (0.85 vs 0.90) or unused config removed"
        )
        return 0
    print(
        f"NOREPRO D15 score_idle={score_idle:.2f}, score_accel={score_accel:.2f}, "
        f"unused_attrs={unused_attrs}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
