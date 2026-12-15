"""Fault Atlas Router — Stage B decision core.

Implements the 5-phase triage walk per COMLab_LLD.md §6.4.
Consumes SanitizedPayload from Stage A, resolves the winning fault_id,
runs analytics, and assembles the final UI output.

Source: COMLab_LLD.md §6.4.
"""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Any, cast

import yaml

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.schemas.ingestion import OrchestratorInboundRequest
from comlab.schemas.response import (
    DifferentialSiblingOut,
    FaultFamilyLit,
    OrchestratorFinalUIOutput,
    PerformanceAnalytics,
)

from comlab.observability._tracer import get_tracer

logger = logging.getLogger(__name__)

__all__ = [
    "FaultAtlasRouter",
]

# P030x pattern for catalyst-damage override (lld: §6.4 step 7)
_P030X_RE = re.compile(r"^P03(?:0[0-9]|1[0-2])$")  # lld: §6.4 catalyst-damage DTC pattern; wiki 07 §RULE_CAT_OVERRIDE

# Abstain thresholds and their sources: wiki 09_calibration_confidence.md §CONCEPT_ABSTAIN (F-D1-12, T-COMA-16)
ABSTAIN_FLOOR: float = 0.80  # wiki: 09_calibration_confidence.md §CONCEPT_ABSTAIN; winner_score below this -> abstain
ABSTAIN_MARGIN: float = 0.02  # wiki: 09_calibration_confidence.md §CONCEPT_ABSTAIN; top1 - top2 within this -> abstain
_MARGIN_EPSILON: float = 1e-9  # wiki: 09_calibration_confidence.md §CONCEPT_ABSTAIN; T-COMA-12 (F-C1-19): absorb binary float noise, as the shim's _FLOAT_EPSILON

# Symptom-prior config path (T-FX-DNA-3)
_PKG_ROOT = Path(__file__).parent.parent
_DEFAULT_PRIOR_PATH = _PKG_ROOT / "config" / "symptom_prior.yaml"
_DEFAULT_DISCRIMINATOR_PATH = _PKG_ROOT / "config" / "tag_discriminator.yaml"
_DEFAULT_TAXONOMY_PATH = _PKG_ROOT / "config" / "proposals" / "taxonomy_backbone.yaml"


# ---------------------------------------------------------------------------
# Trace-context and scoring helpers (the v1 registry row models of lld §8.1 are retired)
# ---------------------------------------------------------------------------


def _expected_family_from_trace_context() -> str:
    """Read harness expected family from OTel baggage when tracing is active."""
    try:
        from opentelemetry import baggage
    except ImportError:
        return ""
    value = baggage.get_baggage("harness.expected_family")
    return str(value or "")


def _expected_rule_rank(
    scored_rules: list[dict[str, Any]], expected_family: str
) -> int:
    """Return 1-based rank for the first scored rule in *expected_family*."""
    if not expected_family:
        return -1
    for idx, rule in enumerate(scored_rules, start=1):
        if rule.get("fault_family") == expected_family:
            return idx
    return -1


def _set_expected_rule_attrs(
    span: Any,
    scored_rules: list[dict[str, Any]],
) -> None:
    """Set Phase D expected-rule attrs when the harness supplied an oracle."""
    expected_family = _expected_family_from_trace_context()
    if not expected_family:
        return
    rank = _expected_rule_rank(scored_rules, expected_family)
    span.set_attribute("router.expected_rule_present", rank > 0)
    span.set_attribute("router.expected_rule_rank", rank)


# ---------------------------------------------------------------------------
# FaultAtlasRouter
# ---------------------------------------------------------------------------


def _within_abstain_margin(winner_score: float, runner_up_score: float) -> bool:
    """F-C1-19 (T-COMA-12): top1 - top2 within ABSTAIN_MARGIN, with float noise absorbed (0.82 - 0.80 abstains)."""
    return winner_score - runner_up_score <= ABSTAIN_MARGIN + _MARGIN_EPSILON


def _discriminator_families(routing_tags: list[str], table: dict[str, Any]) -> set[str]:
    """F-C1-18 (T-COMA-12): the families the routing-tag discriminator lifts, each once, however many tags map to it."""
    return {mapping["family"] for tag in routing_tags if (mapping := table.get(tag)) is not None}


def _reported_score(rule: dict[str, Any]) -> float:
    """T-AUD-364: a scored rule's reported score: its ranking score capped by the shim's ``report_cap``.

    A dict without ``report_cap`` has no ceiling, so it keeps the 1.0 cap.
    """
    return min(float(rule.get("score", 0.0)), float(rule.get("report_cap", 1.0)))


def _reported_fault_score(scored_rules: list[dict[str, Any]], verdict: dict[str, Any]) -> float:
    """F-C1-10 (T-COMA-11): the re-ranked score of the rule the verdict names, not of the new top rule.

    Falls back to the verdict's current confidence when the named rule is not in *scored_rules*.
    """
    code = verdict.get("fault_code")
    for rule in scored_rules:
        if rule.get("rule_id") == code:
            return _reported_score(rule)
    return float(verdict.get("confidence_score", 0.0))


def _rechoice_rule_id(
    scored_rules: list[dict[str, Any]], verdict: dict[str, Any], pre_lift_scores: dict[str, float]
) -> str | None:
    """T-AUD-404, T-AUD-671 D3: the rule the symptom prior or routing-tag lift raised strictly above the verdict's rule, or ``None``.

    The lift exists to "lift a family from runner-up to winner when scores are close" (tag_discriminator.yaml:12-14).
    Compares raw ranking scores; *pre_lift_scores* maps ``rule_id`` to the score before the lift. A no-fault verdict,
    an empty list, an absent named rule, a tie, or a top rule the lift did not raise keeps the verdict.
    """
    if not verdict.get("is_fault_detected") or not scored_rules:
        return None
    top = max(scored_rules, key=lambda r: float(r.get("score", 0.0)))
    top_id = str(top.get("rule_id", ""))
    top_score = float(top.get("score", 0.0))
    if top_id == verdict.get("fault_code") or top_score <= pre_lift_scores.get(top_id, top_score):
        return None
    named = next((r for r in scored_rules if r.get("rule_id") == verdict.get("fault_code")), None)
    if named is None or top_score <= float(named.get("score", 0.0)):
        return None
    return top_id


class FaultAtlasRouter:
    """Stage B decision core. 5-phase triage walk per LLD §6.4.

    Constructor accepts *analytics* per §6.4.
    """

    def __init__(
        self,
        analytics: PowerLossAnalytics,  # lld: §6.4 — injected Stage D
        enable_delta_v2: bool = False,  # consumer: v2 scored_rules re-rank (T-COMV2-DELTA-2)
    ) -> None:
        self._analytics = analytics  # lld: §6.4
        self._prior_table: dict[str, dict[str, Any]] = {}
        self._prior_weight: float = 0.0
        self._max_symptom_prior_weight: float = 0.65
        self._discriminator_table: dict[str, dict[str, Any]] = {}
        self._discriminator_weight: float = 0.0
        self._load_prior_table()
        self._load_discriminator_table()
        self._load_taxonomy_backbone()
        self._enable_delta_v2: bool = enable_delta_v2

    def _load_prior_table(self) -> None:
        """Load symptom-prior config from YAML (T-FX-DNA-3).

        Graceful degrade: missing or malformed config → empty table (no prior).
        """
        try:
            raw = yaml.safe_load(
                _DEFAULT_PRIOR_PATH.read_text(encoding="utf-8")
            )
        except FileNotFoundError:
            logger.warning(
                "Symptom-prior config not found at %s — prior disabled",
                _DEFAULT_PRIOR_PATH,
            )
            return
        except (yaml.YAMLError, OSError) as exc:
            logger.warning(
                "Symptom-prior config unparseable at %s: %s — prior disabled",
                _DEFAULT_PRIOR_PATH,
                exc,
            )
            return
        if raw is None:
            return
        self._prior_weight = float(raw.get("prior_weight", 0.0))
        self._max_symptom_prior_weight = float(raw.get("max_symptom_prior_weight", 0.65))
        self._prior_table = raw.get("mappings", {})
        logger.warning(
            "FaultAtlasRouter loaded %d symptom-prior mappings (weight=%.2f, max_weight=%.2f) from %s",
            len(self._prior_table),
            self._prior_weight,
            self._max_symptom_prior_weight,
            _DEFAULT_PRIOR_PATH,
        )

    def _load_discriminator_table(self) -> None:
        """Load routing-tag discriminator config from YAML (T-FX-REG-3).

        Graceful degrade: missing or malformed config → empty table (no lift).
        """
        try:
            raw = yaml.safe_load(
                _DEFAULT_DISCRIMINATOR_PATH.read_text(encoding="utf-8")
            )
        except FileNotFoundError:
            logger.warning(
                "Tag-discriminator config not found at %s — discriminator disabled",
                _DEFAULT_DISCRIMINATOR_PATH,
            )
            return
        except (yaml.YAMLError, OSError) as exc:
            logger.warning(
                "Tag-discriminator config unparseable at %s: %s — discriminator disabled",
                _DEFAULT_DISCRIMINATOR_PATH,
                exc,
            )
            return
        if raw is None:
            return
        self._discriminator_weight = float(raw.get("discriminator_weight", 0.0))
        self._discriminator_table = raw.get("mappings", {})
        logger.warning(
            "FaultAtlasRouter loaded %d tag-discriminator mappings (weight=%.2f) from %s",
            len(self._discriminator_table),
            self._discriminator_weight,
            _DEFAULT_DISCRIMINATOR_PATH,
        )

    def _load_taxonomy_backbone(self) -> None:
        """Load the proposals registry taxonomy backbone from YAML (T-SEM-2).

        Graceful degrade: missing or malformed config → empty dictionary/list.
        """
        try:
            raw = yaml.safe_load(
                _DEFAULT_TAXONOMY_PATH.read_text(encoding="utf-8")
            )
        except FileNotFoundError:
            logger.warning(
                "Taxonomy backbone config not found at %s — taxonomy loader disabled",
                _DEFAULT_TAXONOMY_PATH,
            )
            self._taxonomy_backbone = []
            return
        except (yaml.YAMLError, OSError) as exc:
            logger.warning(
                "Taxonomy backbone config unparseable at %s: %s — taxonomy loader disabled",
                _DEFAULT_TAXONOMY_PATH,
                exc,
            )
            self._taxonomy_backbone = []
            return
        if raw is None:
            self._taxonomy_backbone = []
            return
        self._taxonomy_backbone = raw.get("families", [])
        logger.warning(
            "FaultAtlasRouter loaded %d taxonomy backbone families from %s",
            len(self._taxonomy_backbone),
            _DEFAULT_TAXONOMY_PATH,
        )

    # ------------------------------------------------------------------
    # §4.2 step 7 — catalyst-damage override
    # ------------------------------------------------------------------

    def apply_catalyst_damage_override(
        self,
        request: OrchestratorInboundRequest,
        analytics_result: PerformanceAnalytics,
    ) -> PerformanceAnalytics:
        """Force CRITICAL_IMMEDIATE_STOP when mil_flashing + P030x DTC present.

        Returns the possibly-mutated analytics block (lld: §6.4 step 7).
        """
        if not request.has_catalyst:  # T-AUD-671 D10: wiki 02 has_catalyst gates the override; no cat, no damage
            return analytics_result

        dtc = request.dtc_lab_output
        if dtc is None or not dtc.mil_flashing:
            return analytics_result

        has_p030x = any(_P030X_RE.match(code) for code in dtc.confirmed_dtcs)
        if not has_p030x:
            return analytics_result

        # Force severity to CRITICAL_IMMEDIATE_STOP (lld: §6.4)
        return PerformanceAnalytics(
            kinetic_power_loss_pct=analytics_result.kinetic_power_loss_pct,
            catalyst_efficiency_index_pct=analytics_result.catalyst_efficiency_index_pct,
            lambda_perception_delta=analytics_result.lambda_perception_delta,
            o2_sensor_bias_verdict=analytics_result.o2_sensor_bias_verdict,
            severity_level="CRITICAL_IMMEDIATE_STOP",  # lld: §6.4 — forced override
        )

    # ------------------------------------------------------------------
    # Differential siblings
    # ------------------------------------------------------------------

    @staticmethod
    def _build_v2_differential_siblings(
        scored_rules: list[dict[str, Any]],
        winner_rule_id: str,
    ) -> list[dict[str, Any]]:
        """Build v2 runtime differential siblings from ranked scored rules."""
        seen: set[str] = {winner_rule_id}
        result: list[dict[str, Any]] = []
        for rule in sorted(scored_rules, key=_reported_score, reverse=True):  # T-AUD-671 D7: reported order
            if len(result) >= 5:
                break
            rule_id = str(rule.get("rule_id", ""))
            if not rule_id or rule_id in seen:
                continue
            seen.add(rule_id)
            sibling = DifferentialSiblingOut(
                fault_id=rule_id,
                fault_name=rule_id,
                fault_family=cast(FaultFamilyLit, str(rule.get("fault_family", "no_fault"))),
                confidence_score=_reported_score(rule),
                source="runtime",
            )
            result.append(sibling.model_dump())
        return result

    # ------------------------------------------------------------------
    # §4.4 → §4.5 — end-to-end route
    # ------------------------------------------------------------------

    def route(self, sanitized: dict[str, Any]) -> OrchestratorFinalUIOutput:
        """Stage B → E entry point: delegate to the v2 registry shim (lld: §6.4)."""
        from comlab.analytics.delta_engine import DeltaEngine
        from registry.integration_shim import (
            NON_STARTER_NO_RULE_CODE as _V2_NS_NO_RULE,
            render_ranked_rule as _v2_render_ranked_rule,
            route_case_with_diagnostics as _v2_route_case_with_diagnostics,
        )

        v2_output, diagnostics = _v2_route_case_with_diagnostics(sanitized)
        scored_rules = diagnostics.get("scored_rules", [])
        pruned_rules = diagnostics.get("pruned_rules", [])
        # Symptom dna may arrive via OrchestratorInboundRequest or raw dict
        _req = sanitized.get("request")
        _symptom_dna: dict = (
            _req.symptom_dna
            if _req is not None and hasattr(_req, "symptom_dna")
            else sanitized.get("symptom_dna", {})
        )
        # FT-3: replay the shim's pre-scoring prune attributions as a
        # phase.prune span, mirroring the v1 rule_pruned event contract so
        # 4DLabWired/_jaeger/analyse_failure_modes.py:_prune_event_buckets
        # (and extract_blueprint.py:_rule_pruned_events) can bucket the
        # REG-V2 pruned cases. Telemetry only — no verdict effect.
        with get_tracer(__name__).start_as_current_span("phase.prune") as prune_span:
            prune_span.set_attribute(
                "router.candidates_in", len(scored_rules) + len(pruned_rules)
            )
            prune_span.set_attribute("router.candidates_out", len(scored_rules))
            for pruned in pruned_rules:
                prune_span.add_event("rule_pruned", {
                    "rule_id": str(pruned.get("rule_id", "")),
                    "prune_reason": str(pruned.get("prune_reason", "")),
                    "failed_gating_key": str(pruned.get("failed_gating_key", "")),
                })
        with get_tracer(__name__).start_as_current_span("phase.rank") as rank_span:
            rank_span.set_attribute("router.candidates_in", len(scored_rules))
            for rule in scored_rules:
                rank_span.add_event("rule_scored", {
                    "rule_id": str(rule.get("rule_id", "")),
                    "score": float(rule.get("score", 0.0)),
                })
            winner_rule_id = str(diagnostics.get("winner_rule_id", "__NONE__"))
            winner_score = (
                float(scored_rules[0].get("score", 0.0))
                if scored_rules and winner_rule_id != "__NONE__"
                else 0.0
            )
            rank_span.set_attribute("router.threshold_miss", False)
            rank_span.set_attribute("router.winner_id", winner_rule_id)
            rank_span.set_attribute("router.winner_score", winner_score)
            rank_span.set_attribute(
                "router.candidates_out", 0 if winner_rule_id == "__NONE__" else 1
            )
            if rank_span.is_recording():
                _set_expected_rule_attrs(rank_span, scored_rules)

        # T-AUD-671 D3: captured before the symptom prior, so a rule the prior or the routing-tag lift raised
        # strictly above the verdict is re-chosen below (T-AUD-404 pattern).
        pre_lift_scores = {str(r.get("rule_id", "")): float(r.get("score", 0.0)) for r in scored_rules}
        # Symptom prior (T-FX-DNA-3) — v2 path: apply bounded additive
        # prior to scored rules and adjust winner confidence_score.
        csv_symptom_v2 = _symptom_dna.get("_csv_primary_symptom", "")
        if csv_symptom_v2 and csv_symptom_v2 in self._prior_table:
            target_family = self._prior_table[csv_symptom_v2]["family"]
            weight = self._prior_weight
            logger.warning(
                "symptom_prior v2: applying prior to %s family (weight=%.2f, "
                "symptom=%s, candidates=%d)",
                target_family,
                weight,
                csv_symptom_v2,
                len(scored_rules),
            )
            for i, rule in enumerate(scored_rules):
                if rule.get("fault_family") == target_family:
                    old_score = float(rule.get("score", 0.0))
                    boosted = min(old_score + weight, 1.0)
                    scored_rules[i]["score"] = boosted
                    logger.warning(
                        "symptom_prior v2: boosted %s score %.3f → %.3f",
                        rule.get("rule_id", "?"),
                        old_score,
                        boosted,
                    )
            # Re-sort by score descending
            scored_rules.sort(
                key=lambda r: float(r.get("score", 0.0)), reverse=True
            )
            # Update winner_score in output if top rule is the winner
            if scored_rules and v2_output.get("diagnostic_verdict", {}).get(
                "is_fault_detected"
            ):
                new_top_score = _reported_fault_score(scored_rules, v2_output["diagnostic_verdict"])
                new_top = scored_rules[0]
                v2_output["diagnostic_verdict"]["confidence_score"] = new_top_score
                v2_output["diagnostic_verdict"]["confidence"] = new_top_score  # alias
                logger.warning(
                    "symptom_prior v2: new winner=%s score=%.3f family=%s",
                    new_top.get("rule_id", "?"),
                    new_top_score,
                    new_top.get("fault_family", "?"),
                )
        else:
            logger.warning(
                "symptom_prior v2: skipped — symptom=%r in_table=%s table_size=%d weight=%.2f",
                csv_symptom_v2,
                csv_symptom_v2 in self._prior_table if csv_symptom_v2 else "N/A (empty)",
                len(self._prior_table),
                self._prior_weight,
            )

        # Routing-tag discriminator (T-FX-REG-3) — v2 path.
        # Apply bounded additive lift for each routing_tag whose mapped
        # family appears in scored_rules.
        _v2_routing_tags: list[str] = []
        if (
            _req is not None
            and hasattr(_req, "dtc_lab_output")
            and _req.dtc_lab_output is not None
        ):
            _v2_routing_tags = _req.dtc_lab_output.routing_tags
        lift_families = _discriminator_families(_v2_routing_tags, self._discriminator_table)
        for i, rule in enumerate(scored_rules):
            if rule.get("fault_family") in lift_families:
                old_score = float(rule.get("score", 0.0))
                boosted = min(old_score + self._discriminator_weight, 1.0)
                scored_rules[i]["score"] = boosted
        # Re-sort after discriminator
        if _v2_routing_tags:
            scored_rules.sort(
                key=lambda r: float(r.get("score", 0.0)), reverse=True
            )
            if scored_rules and v2_output.get("diagnostic_verdict", {}).get(
                "is_fault_detected"
            ):
                new_top_score = _reported_fault_score(scored_rules, v2_output["diagnostic_verdict"])
                v2_output["diagnostic_verdict"]["confidence_score"] = new_top_score
                v2_output["diagnostic_verdict"]["confidence"] = new_top_score
        # T-AUD-404: a lifted rule now strictly above the shim's verdict becomes the verdict.
        rechosen_id = _rechoice_rule_id(scored_rules, v2_output.get("diagnostic_verdict", {}), pre_lift_scores)
        if rechosen_id is not None:
            rechosen = next(r for r in scored_rules if r.get("rule_id") == rechosen_id)
            v2_output = _v2_render_ranked_rule(sanitized, rechosen_id, _reported_score(rechosen))

        # Two-point delta signature (T-COMV2-DELTA-2) — production-default
        # v2 scored_rules re-rank. The independent default-off flag contains
        # blast radius; DeltaEngine owns all band/architecture/validity gates.
        if self._enable_delta_v2:
            request: OrchestratorInboundRequest = sanitized["request"]
            delta_signature = DeltaEngine.compute_delta_signature(request)
            delta_applied = False
            for rule in scored_rules:
                old_score = float(rule.get("score", 0.0))
                boosted, applied = DeltaEngine.apply_rank_score(
                    old_score,
                    str(rule.get("fault_family", "")),
                    delta_signature,
                )
                if applied:
                    rule["score"] = boosted
                    delta_applied = True
            if delta_applied:
                scored_rules.sort(
                    key=lambda r: float(r.get("score", 0.0)), reverse=True
                )
                top_rule = scored_rules[0]
                v2_output = _v2_render_ranked_rule(
                    sanitized,
                    str(top_rule.get("rule_id", "")),
                    _reported_score(top_rule),
                )

        verdict_dict = v2_output.get("diagnostic_verdict", {})
        is_fault = verdict_dict.get("is_fault_detected", False)
        winner_score = float(verdict_dict.get("confidence_score", 0.0))
        winner_rule_id = str(verdict_dict.get("fault_code", ""))

        winner_family = verdict_dict.get("fault_family")
        top2_score = None
        for rule in scored_rules:  # T-AUD-671 D7: the highest reported rival, not the first by ranking score
            r_id = str(rule.get("rule_id", ""))
            if r_id and r_id != winner_rule_id:
                rule_family = rule.get("fault_family")
                if rule_family != winner_family:
                    reported = _reported_score(rule)
                    if top2_score is None or reported > top2_score:
                        top2_score = reported

        abstained = False
        abstain_reason = None
        if winner_rule_id == _V2_NS_NO_RULE:
            # T-COMA-1: no non_starter rule matches a will_not_start session.
            abstained = True
            abstain_reason = "no_rule"
        elif not scored_rules:
            # T-COMA-6 (F-C1-1): no rule fired, not even NF-001/NF-002, so the evidence does not certify a
            # healthy car: keep the no-fault verdict and abstain.
            abstained = True
            abstain_reason = "no_rule"
        elif is_fault:
            if winner_score < ABSTAIN_FLOOR:
                abstained = True
                abstain_reason = "floor"
            elif top2_score is not None and _within_abstain_margin(winner_score, top2_score):
                abstained = True
                abstain_reason = "margin"
        elif top2_score is not None and _within_abstain_margin(winner_score, top2_score):
            # T-AUD-671 D4: a no-fault winner that a fault rule outscores or nearly ties is not a confirmed healthy car.
            abstained = True
            abstain_reason = "margin"

        verdict_dict["abstained"] = abstained
        verdict_dict["abstain_reason"] = abstain_reason

        if is_fault or abstain_reason == "margin":  # T-AUD-671 D4: a margin-abstained no-fault verdict shows its rivals
            verdict_dict["differential_siblings"] = self._build_v2_differential_siblings(
                scored_rules,
                winner_rule_id,
            )

        # F-C1-4 (T-COMA-7): the catalyst-damage override (wiki 07 §RULE_CAT_OVERRIDE, ADR-0010) runs on top of
        # any verdict on this path too; it reads only the request's DTC block.
        v2_result = OrchestratorFinalUIOutput(**v2_output)
        if isinstance(_req, OrchestratorInboundRequest) and _req.gas_lab_output is not None:
            # T-AUD-671 D11: Stage D (wiki 07 §STAGE_D) quantifies the verdict; only its power loss replaces the shim's
            # fixed 0.0 (severity and catalyst index stay the shim's, T-AUD-824 C1/C2; absent gas is T-AUD-922).
            # Absent vehicle_dna / perception result: compute()'s own defaults (lld: §7); the aggregator overwrites both
            # perception fields after route().
            perception = sanitized.get("perception_result")
            stage_d = self._analytics.compute(
                _req,
                cylinder_count=_req.metadata.cylinder_count,
                downstream_o2_present=(
                    _req.vehicle_dna.vin_dna.emissions.downstream_o2_present if _req.vehicle_dna is not None else False
                ),
                has_catalyst=_req.has_catalyst,
                lambda_perception_delta=perception.lambda_perception_delta if perception is not None else 0.0,
                o2_sensor_bias_verdict=(
                    perception.bias_verdict.value
                    if perception is not None and perception.bias_verdict is not None
                    else None
                ),
            )
            v2_result = v2_result.model_copy(
                update={
                    "performance_analytics": v2_result.performance_analytics.model_copy(
                        update={"kinetic_power_loss_pct": stage_d.kinetic_power_loss_pct}
                    )
                }
            )
        if isinstance(_req, OrchestratorInboundRequest):
            v2_result = v2_result.model_copy(
                update={
                    "performance_analytics": self.apply_catalyst_damage_override(
                        _req, v2_result.performance_analytics
                    )
                }
            )
        return v2_result
