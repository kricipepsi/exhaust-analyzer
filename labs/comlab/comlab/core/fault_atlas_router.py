"""Fault Atlas Router — Stage B decision core.

Implements the 5-phase triage walk per COMLab_LLD.md §6.4.
Consumes SanitizedPayload from Stage A, resolves the winning fault_id,
enriches from the KG, runs analytics, and assembles the final UI output.

Source: COMLab_LLD.md §6.4.
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any, TypedDict, cast

import yaml

from pydantic import BaseModel, Field

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.ecu_hardware_checker import ECUHardwareChecker
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.schemas.ingestion import OrchestratorInboundRequest
from comlab.schemas.kg import KGNode
from comlab.schemas.response import (
    DifferentialSiblingOut,
    FaultFamilyLit,
    OrchestratorFinalUIOutput,
    PerformanceAnalytics,
)
from comlab.schemas.vocabulary import (
    VEValidity,
)

from comlab.observability._tracer import get_tracer

logger = logging.getLogger(__name__)

__all__ = [
    "ConfidenceScoring",
    "CrossDomainMatrix",
    "DTCLabStatusRule",
    "FaultAtlasRouter",
    "OBDConstraint",
    "RegistryFile",
    "RegistryRow",
    "TriageVerdict",
]

# Sentinel fault_id returned when no rule fires (lld: §6.4)
_UNKNOWN_FAULT_ID: str = "ERR-UNKNOWN-000"  # lld: §6.4 sentinel

# P030x pattern for catalyst-damage override (lld: §6.4 step 7)
_P030X_RE = re.compile(r"^P030[0-9]$")  # lld: §6.4 catalyst-damage DTC pattern; wiki 07 §RULE_CAT_OVERRIDE

# Minimum confidence threshold for fault verdict routing (lld: §6.4)
# Values below this produce no_fault even when a rule matches — the evidence
# is too weak to act on without corroborating data.  Same boundary used for
# HIGH_ASSURANCE vs DEGRADED_ASSURANCE labeling at route() line ~810.
MIN_CONFIDENCE_THRESHOLD: float = 0.70  # lld: §6.4

# Abstain thresholds and their sources: wiki 09_calibration_confidence.md §CONCEPT_ABSTAIN (F-D1-12, T-COMA-16)
ABSTAIN_FLOOR: float = 0.80  # wiki: 09_calibration_confidence.md §CONCEPT_ABSTAIN; winner_score below this -> abstain
ABSTAIN_MARGIN: float = 0.02  # wiki: 09_calibration_confidence.md §CONCEPT_ABSTAIN; top1 - top2 within this -> abstain
_MARGIN_EPSILON: float = 1e-9  # T-COMA-12 (F-C1-19): absorb binary float noise, as the shim's _FLOAT_EPSILON
_OPEN_LOOP_TRIM_CONFIDENCE_CAP = 0.60  # wiki: 08_scoring_to_fusion_rework.md §CONCEPT_EVIDENCE_INPUTS
# below MIN_CONFIDENCE_THRESHOLD so open-loop trim evidence cannot win.
_SCORE_CEILING = 1.0  # wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER
_EVIDENCE_PROMOTION_CONFIDENCE = 0.80  # wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER
_EVIDENCE_DEMOTION_CAP = 0.60  # wiki: 08_scoring_to_fusion_rework.md §CONCEPT_EVIDENCE_INPUTS
_INCOMPLETE_OXIDATION_SUPPORTED_CAP = 0.90  # wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER
_INCOMPLETE_OXIDATION_UNSUPPORTED_CAP = 0.75  # wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER

_BANK_ASYMMETRY_BOUND_PCT = 5.0
# wiki: 08_scoring_to_fusion_rework.md §CONCEPT_EVIDENCE_INPUTS;
# 02_lab_input_contract.md §2 authority bands.
_NO_EVIDENCE_CONFIDENCE = 0.0
# wiki: 08_scoring_to_fusion_rework.md §CONCEPT_EVIDENCE_INPUTS — unavailable
# and symmetric inputs abstain rather than contribute evidence.
_BANK_ASYMMETRY_CONFIDENCE = 0.80
# wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER provisional high-assurance band.
_BANK_ASYMMETRY_LEGACY_CONFIDENCE_CAP = 0.50
# wiki: 04_horizon_eras.md §CONCEPT_LEGACY (trims unreliable/absent);
# 09_calibration_confidence.md §CONCEPT_CONF_TIER degraded-assurance lower bound.
_ECU_FUSE_RAILED_TRIM_PCT = 25.0  # wiki: 02_lab_input_contract.md §2 line 70
_ECU_FUSE_CONFIDENCE = 0.80  # wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER
_O2_STOICH_LAMBDA_LO = 0.97  # wiki: 02_lab_input_contract.md §1 CONCEPT_GAS_INPUT
_O2_STOICH_LAMBDA_HI = 1.03  # wiki: 02_lab_input_contract.md §1 CONCEPT_GAS_INPUT
_O2_OFFSET_CONFIDENCE = 0.80  # wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER
_VE_EVIDENCE_CONFIDENCE = 0.80
# wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER provisional
# high-assurance band.
_VE_TARGETS: dict[VEValidity, tuple[str, str]] = {
    VEValidity.FAULT_VE_IDLE_COLLAPSE: ("ERR-LC-001", "lean_condition"),
    VEValidity.FAULT_MAF_CONTAMINATION: ("ERR-LC-002", "lean_condition"),
    VEValidity.FAULT_VE_SENSOR_SKEW: ("ERR-SF-008", "sensor_fault"),
}
# wiki: 06_fault_atlas_families.md §CONCEPT_FAM_LEAN / §CONCEPT_FAM_SENSOR;
# 02_lab_input_contract.md §2 line 55 and §4 CONCEPT_DNA_INPUT.
_BANK_LOCALIZED_FAMILIES = frozenset({
    "lean_condition",
    "rich_mixture",
    "sensor_fault",
})
# wiki: 06_fault_atlas_families.md §CONCEPT_FAMILIES — one-bank vacuum leak,
# injector, and O2 causes map to these three fault families.
_NOSTART_CONFIDENCE = 0.80
# wiki: 09_calibration_confidence.md §CONCEPT_CONF_TIER
_NOSTART_SECURITY_NODES = frozenset({"ERR-NS-005"})
_NOSTART_MECHANICAL_NODES = frozenset({"ERR-NS-001", "ERR-NS-002", "ERR-NS-003", "ERR-NS-004"})
# wiki: 06_fault_atlas_families.md §CONCEPT_FAM_NONSTART + config/kg/non_starter.json
_MISFIRE_FALSE_LEAN_TRIM_PCT = 15.0  # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
_SINGLE_CYLINDER_DOMINANCE_RATIO = 0.70  # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
_MAF_CALIBRATION_DRIFT_PCT = 5.0  # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
_MAF_COMPONENT_FAULT_PCT = 12.0  # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
_LTFT_CELL_LEAN_BOUND_PCT = 5.0  # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
_STANDARD_SEA_LEVEL_BARO_KPA = 101.325  # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
_DEFAULT_DEVIATION_TOLERANCE_RATIO = 0.10  # wiki: 08_scoring_to_fusion_rework.md §CONCEPT_EVIDENCE_INPUTS

# Symptom-prior config path (T-FX-DNA-3)
_PKG_ROOT = Path(__file__).parent.parent
_DEFAULT_PRIOR_PATH = _PKG_ROOT / "config" / "symptom_prior.yaml"
_DEFAULT_DISCRIMINATOR_PATH = _PKG_ROOT / "config" / "tag_discriminator.yaml"
_DEFAULT_TAXONOMY_PATH = _PKG_ROOT / "config" / "proposals" / "taxonomy_backbone.yaml"


# ---------------------------------------------------------------------------
# Registry row models (lld: §8.1)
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


class OBDConstraint(BaseModel):
    """A single PID constraint within a registry rule's obd_live_pids block."""
    operator: str
    value: Any  # scalar or [low, high] for IN_RANGE


class DTCLabStatusRule(BaseModel):
    """DTC matching rule within a registry entry's cross_domain_matrix."""
    active_mil: bool = False
    p_code_match: list[str] = Field(default_factory=list)
    fallback_strategy: str = "PROCEED_ON_MATCH_OR_EMPTY"  # lld: §8.1


class CrossDomainMatrix(BaseModel):
    """Cross-domain evidence matrix for one registry rule."""
    gas_lab_state: str
    obd_live_pids: dict[str, OBDConstraint] = Field(default_factory=dict)
    dtc_lab_status: DTCLabStatusRule = Field(default_factory=DTCLabStatusRule)


class ConfidenceScoring(BaseModel):
    """Confidence scoring parameters for one registry rule."""
    base_weight: float = Field(ge=0.0, le=1.0)  # lld: §8.1
    bonus_on_dtc_match: float = Field(ge=0.0, le=0.5)  # lld: §8.1 cap 0.5 (T-AUD-136)


class RegistryRow(BaseModel):
    """One rule in the global fault registry. Validated at boot."""
    fault_id: str
    fault_name: str = ""  # lld: §8.1 — optional in some entries
    target_horizons: list[str]
    preconditions: dict[str, Any] = Field(default_factory=dict)
    ui_diagnostic_string: str = ""
    cross_domain_matrix: CrossDomainMatrix
    confidence_scoring: ConfidenceScoring
    fallback_strategy: str | None = None  # top-level fallback override
    routing_tag: str | None = None  # lld: §8.1 — DTCRoutingTag value for tag-based matching
    perception_flag: str | None = None  # lld: §8.1 — ChemicalSignature bias verdict for perception-based matching


class RegistryFile(BaseModel):
    """Top-level shape of global_fault_registry.json."""
    registry: list[RegistryRow]


class TriageVerdict(TypedDict):
    """Internal result from execute_triage_loop → route()."""
    winner: RegistryRow | None  # None → OPTIMAL_HEALTH sentinel
    winner_score: float
    runner_ups: list[tuple[RegistryRow, float]]  # at most 3 (HLD §4.2 step 8)


# ---------------------------------------------------------------------------
# PID resolver — maps registry PID names to runtime values on the request
# ---------------------------------------------------------------------------

# Each registry PID key resolves to a field on the freeze_frame or OBD data.
# wiki: DTC_VOCABULARY §12 — freeze-frame PID inventory
# ---------------------------------------------------------------------------
# FaultAtlasRouter
# ---------------------------------------------------------------------------


def _within_abstain_margin(winner_score: float, runner_up_score: float) -> bool:
    """F-C1-19 (T-COMA-12): top1 - top2 within ABSTAIN_MARGIN, with float noise absorbed (0.82 - 0.80 abstains)."""
    return winner_score - runner_up_score <= ABSTAIN_MARGIN + _MARGIN_EPSILON


def _discriminator_families(routing_tags: list[str], table: dict[str, Any]) -> set[str]:
    """F-C1-18 (T-COMA-12): the families the routing-tag discriminator lifts, each once, however many tags map to it."""
    return {mapping["family"] for tag in routing_tags if (mapping := table.get(tag)) is not None}


def _reported_fault_score(scored_rules: list[dict[str, Any]], verdict: dict[str, Any]) -> float:
    """F-C1-10 (T-COMA-11): the re-ranked score of the rule the verdict names, not of the new top rule.

    Falls back to the verdict's current confidence when the named rule is not in *scored_rules*.
    """
    code = verdict.get("fault_code")
    for rule in scored_rules:
        if rule.get("rule_id") == code:
            return float(rule.get("score", 0.0))
    return float(verdict.get("confidence_score", 0.0))


class FaultAtlasRouter:
    """Stage B decision core. 5-phase triage walk per LLD §6.4.

    Constructor accepts *(registry_path, kg, analytics)* per §6.4.
    """

    def __init__(
        self,
        registry_path: str | Path,
        kg: FaultAtlasKG,  # lld: §6.4 — injected KG resolver
        analytics: PowerLossAnalytics,  # lld: §6.4 — injected Stage D
        enable_delta: bool = False,  # consumer: Phase 5 delta rank input (T-COMV2-DELTA-1D)
        enable_delta_v2: bool = False,  # consumer: v2 scored_rules re-rank (T-COMV2-DELTA-2)
        enable_bank_fuse: bool = False,  # consumer: Phase 5 bank-asymmetry evidence
        enable_misfire_loc: bool = False,  # consumer: Phase 5 misfire localiser evidence
        enable_maf_lin: bool = False,  # consumer: Phase 5 MAF linearity ladder evidence
        enable_ltft_cell: bool = False,  # consumer: Phase 5 load-cell LTFT classification
        enable_ctxmod: bool = False,  # consumer: Phase 5 load_state context modifier (T-COMV2-CTXMOD-1)
        enable_ecu_fuse: bool = False,  # consumer: Phase 5 ecu_fault evidence
        enable_ve_gate: bool = False,  # consumer: Phase 5 VE circularity evidence
        enable_fuelsys_gate: bool = False,  # consumer: Phase 5 fuel-loop trim gate
        enable_ecu_hw: bool = False,  # consumer: Phase 5 ECU hardware-lie evidence
        enable_o2_offset: bool = False,  # consumer: Phase 5 wideband-offset evidence
        enable_nostart: bool = False,  # consumer: Phase 5 no-start branch (T-COMV2-NOSTART-1)
    ) -> None:
        self.registry_path = Path(registry_path)
        self._kg = kg  # lld: §6.4
        self._analytics = analytics  # lld: §6.4
        self.registry: list[RegistryRow] = []
        self._remediation_map: dict[str, str] = {}
        self._prior_table: dict[str, dict[str, Any]] = {}
        self._prior_weight: float = 0.0
        self._max_symptom_prior_weight: float = 0.65
        self._discriminator_table: dict[str, dict[str, Any]] = {}
        self._discriminator_weight: float = 0.0
        self._load_registry()
        self._load_prior_table()
        self._load_discriminator_table()
        self._load_taxonomy_backbone()
        self._enable_delta: bool = enable_delta
        self._enable_delta_v2: bool = enable_delta_v2
        self._enable_bank_fuse: bool = enable_bank_fuse
        self._enable_misfire_loc: bool = enable_misfire_loc
        self._enable_maf_lin: bool = enable_maf_lin
        self._enable_ltft_cell: bool = enable_ltft_cell
        self._enable_ctxmod: bool = enable_ctxmod
        self._enable_ecu_fuse: bool = enable_ecu_fuse
        self._enable_ve_gate: bool = enable_ve_gate
        self._enable_fuelsys_gate: bool = enable_fuelsys_gate
        self._enable_ecu_hw: bool = enable_ecu_hw
        self._enable_o2_offset: bool = enable_o2_offset
        self._enable_nostart: bool = enable_nostart
        self._ecu_hw_checker = ECUHardwareChecker()

    # ------------------------------------------------------------------
    # §4.2 step 1 — registry loader
    # ------------------------------------------------------------------

    def _load_registry(self) -> None:
        """Load + validate ``global_fault_registry.json`` at boot.

        Raises ValueError on schema violation or empty registry.
        """
        raw = json.loads(self.registry_path.read_text(encoding="utf-8"))
        try:
            parsed = RegistryFile.model_validate(raw)
        except Exception as exc:
            raise ValueError(
                f"Registry validation failed for {self.registry_path}: {exc}"
            ) from exc

        if not parsed.registry:
            raise ValueError(f"Registry file {self.registry_path} has zero rules")

        self.registry = parsed.registry

        # Load remediation_map for generate_remediation fallback (lld: §6.4)
        remediation_raw = raw.get("remediation_map", {})
        if isinstance(remediation_raw, dict):
            self._remediation_map = remediation_raw

        logger.info(
            "FaultAtlasRouter loaded %d registry rules from %s",
            len(self.registry),
            self.registry_path,
        )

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
    # §4.2 step 6 — relational operator evaluator
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # §4.2 steps 2 + 3 + 4 — candidate pruning
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # §4.2 step 5 + scoring — triage walk
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # §4.2 step 7 — catalyst-damage override
    # ------------------------------------------------------------------

    def apply_catalyst_damage_override(
        self,
        verdict: TriageVerdict,
        request: OrchestratorInboundRequest,
        analytics_result: PerformanceAnalytics,
    ) -> PerformanceAnalytics:
        """Force CRITICAL_IMMEDIATE_STOP when mil_flashing + P030x DTC present.

        Returns the possibly-mutated analytics block (lld: §6.4 step 7).
        """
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
    def _resolve_output_fault_family(
        kg: FaultAtlasKG,
        fault_id: str,
    ) -> FaultFamilyLit:
        """Resolve an output fault family for a sibling payload."""
        try:
            return kg.resolve(fault_id).fault_family
        except KeyError:
            return "no_fault"

    @staticmethod
    def _build_v2_differential_siblings(
        scored_rules: list[dict[str, Any]],
        winner_rule_id: str,
    ) -> list[dict[str, Any]]:
        """Build v2 runtime differential siblings from ranked scored rules."""
        seen: set[str] = {winner_rule_id}
        result: list[dict[str, Any]] = []
        for rule in scored_rules:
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
                confidence_score=float(rule.get("score", 0.0)),
                source="runtime",
            )
            result.append(sibling.model_dump())
        return result

    def build_differential_siblings(
        self,
        kg_node: KGNode,
        existing: list[DifferentialSiblingOut] | None = None,
    ) -> list[DifferentialSiblingOut]:
        """Build DifferentialSiblingOut entries from a KG node's
        differential_siblings list.

        Editor-curated siblings are appended after any *existing* runtime-scored
        entries, capped at 5 total per LLD §3.3 Q1.
        """
        result: list[DifferentialSiblingOut] = list(existing or [])
        cap: int = 5  # lld: §3.3 Q1 ruling

        for sibling_id in kg_node.differential_siblings:
            if len(result) >= cap:
                break
            if any(s.fault_id == sibling_id for s in result):
                continue
            result.append(
                DifferentialSiblingOut(
                    fault_id=sibling_id,  # lld: §3.3
                    fault_name=sibling_id,  # lld: §3.3
                    fault_family=self._resolve_output_fault_family(
                        self._kg,
                        sibling_id,
                    ),
                    confidence_score=None,  # lld: §3.3 — editor-curated = no runtime score
                    source="editor_curated",  # lld: §3.3 — UI badge
                )
            )

        return result

    # ------------------------------------------------------------------
    # Remediation lookup
    # ------------------------------------------------------------------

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

        # Symptom prior (T-FX-DNA-3) — v2 path: apply bounded additive
        # prior to scored rules and adjust winner confidence_score.
        csv_symptom_v2 = _symptom_dna.get("_csv_primary_symptom", "")
        if csv_symptom_v2 and csv_symptom_v2 in self._prior_table:
            target_family = self._prior_table[csv_symptom_v2]["family"]
            # Calculate applied weight with load_state modifier if enable_ctxmod is True
            weight = self._prior_weight
            if self._enable_ctxmod:
                # wiki: 10_differential_and_symptom_prior.md §RULE_SYMPTOM_PRIOR line64 (CTXMOD consumes load_state as context modifier, caps at 65 % trust) + config/proposals/entries.yaml COMLab-B (max_symptom_prior_weight 0.65)
                load_state = _symptom_dna.get("environmental_conditions", {}).get("load_state")
                if load_state:
                    symptom_info = self._prior_table[csv_symptom_v2]
                    multiplier = 1.0
                    if isinstance(symptom_info, dict) and "modifiers" in symptom_info:
                        multiplier = float(symptom_info["modifiers"].get(load_state, 1.0))
                    weight *= multiplier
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
                    boosted = old_score + weight
                    if self._enable_ctxmod:
                        # Ceiling is unconditional once symptom-prior is in play, but never drags down score below pre-boost score
                        boosted = min(boosted, max(old_score, self._max_symptom_prior_weight))
                    else:
                        boosted = min(boosted, 1.0)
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
                    float(top_rule.get("score", 0.0)),
                )

        verdict_dict = v2_output.get("diagnostic_verdict", {})
        is_fault = verdict_dict.get("is_fault_detected", False)
        winner_score = float(verdict_dict.get("confidence_score", 0.0))
        winner_rule_id = str(verdict_dict.get("fault_code", ""))

        winner_family = verdict_dict.get("fault_family")
        top2_score = None
        for rule in scored_rules:
            r_id = str(rule.get("rule_id", ""))
            if r_id and r_id != winner_rule_id:
                rule_family = rule.get("fault_family")
                if rule_family != winner_family:
                    top2_score = float(rule.get("score", 0.0))
                    break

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

        verdict_dict["abstained"] = abstained
        verdict_dict["abstain_reason"] = abstain_reason

        if is_fault:
            verdict_dict["differential_siblings"] = self._build_v2_differential_siblings(
                scored_rules,
                winner_rule_id,
            )

        # F-C1-4 (T-COMA-7): the catalyst-damage override (wiki 07 §RULE_CAT_OVERRIDE, ADR-0010) runs on top of
        # any verdict on this path too; it reads only the request's DTC block.
        v2_result = OrchestratorFinalUIOutput(**v2_output)
        if isinstance(_req, OrchestratorInboundRequest):
            v2_result = v2_result.model_copy(
                update={
                    "performance_analytics": self.apply_catalyst_damage_override(
                        None, _req, v2_result.performance_analytics  # type: ignore[arg-type]  # verdict unused
                    )
                }
            )
        return v2_result
