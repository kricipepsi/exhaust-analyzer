"""Registry v2 integration shim — wires the 68-rule v2 registry into the
COMLab fault-atlas router (the only routing path since T-AUD-148 retired the switch).

This module is the **first place v2's evaluation semantics are pinned down**.
The 6-step algorithm below is the spec — all 13 REG-V2-AUTHOR-* tasks have
implicitly assumed it; this module makes it explicit.

Self-contained: imports only stdlib + Pydantic v2 + ``registry.schema_v2``.
No imports from any lab, COMLab, or 4DLabWired. ``test_no_unauthorised_imports``
in ``registry/tests/test_integration_shim.py`` enforces this via AST.

==============================================================================
Evaluation algorithm (6 steps, per REG-V2-INTEGRATE spec §Context)
==============================================================================

1. **Firing predicate (per rule).** A rule fires iff **(a)** every ``GATING``
   evidence entry across ``chemistry_evidence``, ``obd_evidence``,
   ``dtc_evidence`` is satisfied by the observed payload, **AND** **(b)** at
   least one evidence row of any tier (GATING, DEFINITIVE, or SUGGESTIVE) is
   satisfied. Missing data (e.g. ``chemistry is None``) means the GATING
   entry is unsatisfied — **hard-absence semantics**. This is the assumption
   CS-002 depends on; ``test_cs_002_no_fire_on_missing_chemistry`` enforces it.

   The "≥1 satisfied evidence row" half of the predicate is a **spec
   clarification** — REG-V2-INTEGRATE §Context step 1 was silent on rules
   with zero GATING entries. ~60% of authored rules (e.g. MF-001, CF-001)
   carry no GATING; the literal spec reading would have made them fire on
   every input including empty payloads. Option 1 (chosen): require positive
   evidence to fire. Increments at step 2 are unchanged. See
   ``REG-V2-INTEGRATE-SPEC-PATCH`` follow-up. A satisfied ``none_present`` DTC
   row is absence, not positive evidence: it gates and scores but does not
   count for (b) (T-AUD-108; MW-006 fired on an empty payload).

2. **Score accumulation (per firing rule).** Start at ``base_weight``.
   For each satisfied ``DEFINITIVE`` entry across the three evidence lists,
   add ``+0.10``. For each satisfied ``SUGGESTIVE`` entry, add ``+0.05``.
   (Numeric constants: convention REG-V2-INTEGRATE spec §Context step 2 —
   initial evidence-tier increments; revisit if PASS rate plateaus.)

3. **Ceiling clamp.** If the rule has ``confidence_ceiling`` set, the rule's
   score is ``min(score, confidence_ceiling)``. If ``confidence_ceiling`` is
   ``None``, clamp at the hard cap ``1.0``.

4. **Competition resolution.** Group firing rules by ``competition_group``.
   Within each group, the rule with the highest clamped score wins; ties
   broken by ``base_weight`` desc, then ``rule_id`` asc (deterministic).
   Each group emits one verdict.

5. **Top-fault selection.** Across all groups' emitted verdicts, the one with
   the highest clamped score is the top fault (cross-group selection). Ties
   broken the same way (``base_weight`` desc, then ``rule_id`` asc).

6. **Output shape.** Translate the winning rule's ``fault_family`` and clamped
   score into the same ``OrchestratorFinalUIOutput`` shape v1 returns:
   ``fault_id = rule_id`` (e.g. ``"CS-002"``); ``fault_name = description``;
   ``ui_diagnostic_string = description``; ``confidence = clamped_score``;
   perception enrichment fields = passthrough defaults. On no-fire, return
   the v1 no-fault sentinel: ``fault_code = "OPTIMAL_HEALTH"``,
   ``fault_family = "no_fault"``, ``severity_level = "OPTIMAL_HEALTH"``.

==============================================================================
CS-002 router-assumption gate
==============================================================================

Unplanned-follow-up ``CS-002-router-assumption`` (REGISTRY_PROGRESS.md L62):
*"CS-002 NORMAL_OPERATION-GATING assumes COMLab router treats missing
chemistry as 'rule does not fire' (hard-absence), not 'default to NORMAL'
(imputation)."*

Step 1 above implements hard-absence. ``test_cs_002_no_fire_on_missing_chemistry``
and ``test_cs_002_fires_on_normal_chemistry`` form the paired gate: the first
proves missing chemistry suppresses CS-002, the second proves the suppression
is specifically about absence (not a blanket "CS-002 never fires" bug).
"""

from __future__ import annotations

import json
from enum import StrEnum
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from registry.schema_v2 import (
    ChemistryEvidence,
    ChemistryState,
    DTCEvidence,
    DTCRoutingTag,
    EvidenceTier,
    FaultFamily,
    OBDEvidence,
    Rule,
    RuleSet,
)
from registry.shim.payload_mirrors import (
    resolve_session_id,
    resolve_user_input_echo_audit,
)

# =============================================================================
# Constants
# =============================================================================

_DEFAULT_RULES_DIR = Path(__file__).parent / "rules"

# The 16 fault-family files REG-V2 currently ships. A missing file is fatal —
# the shim refuses to construct against a partial registry.
_EXPECTED_RULE_FILES: frozenset[str] = frozenset(
    {
        "cam_timing.json",
        "catalyst_failure.json",
        "charging_system.json",
        "ecu_fault.json",
        "exhaust_leak.json",
        "ignition_fault.json",
        "invalid_input.json",
        "lean_condition.json",
        "mechanical_wear.json",
        "misfire.json",
        "no_fault.json",
        "non_starter.json",
        "overheating.json",
        "rich_mixture.json",
        "sensor_fault.json",
        "vacuum_leak.json",
    }
)

# Tier-increment constants — convention: REG-V2-INTEGRATE spec §Context step 2.
# If cutover gate fails (v2 PASS < v1 PASS), do NOT silently adjust these;
# halt the task and hand off to REG-V2-INTEGRATE-TUNE.
_TIER_BONUS_DEFINITIVE: float = 0.10  # convention: REG-V2-INTEGRATE spec §Context step 2
_TIER_BONUS_SUGGESTIVE: float = 0.05  # convention: REG-V2-INTEGRATE spec §Context step 2

# Empirical, Jaeger run 20260530-132635 FT-1 rank-2 slice: non-zero winner-vs-
# expected gaps are 0.05; exact edge included to recover that observed bucket.
_EVIDENCE_TIEBREAK_SCORE_BAND: float = 0.05
_FLOAT_EPSILON: float = 1e-9  # convention: absorb binary float noise at band edge

# Score ceiling when a Rule has confidence_ceiling=None. Per locked design,
# None means "no ceiling", so the score may reach the hard cap.
_CONFIDENCE_HARD_CAP: float = 1.0  # convention: clamp upper bound; no rule may exceed

# No-fault sentinel — matches v1's actual return at fault_atlas_router.py L806-836.
# NOT the literal ERR-UNKNOWN-000 (defined at L42 but never used in output).
_NO_FAULT_FAULT_CODE: str = "OPTIMAL_HEALTH"  # wiki: matches fault_atlas_router.py L808
_NO_FAULT_FAULT_NAME: str = "no_fault_detected"  # wiki: matches fault_atlas_router.py L809
_NO_FAULT_FAMILY: str = FaultFamily.NO_FAULT.value  # wiki: matches FaultFamily.NO_FAULT
_NO_FAULT_SEVERITY: str = "OPTIMAL_HEALTH"  # wiki: matches v1 PerformanceAnalytics.severity_level
_NO_FAULT_HEADLINE: str = "No fault detected"  # wiki: matches v1 L810 (KG-overridable, default form)
_NO_FAULT_REMEDIATION: str = "No repair action required."  # wiki: matches v1 L811

# T-AUD-1094: no rule fires and nothing shows a healthy car either. The code stays the OPTIMAL_HEALTH sentinel (wiki 07);
# the severity and the text do not claim health.
_UNKNOWN_NAME: str = "The readings match no known fault or healthy pattern"
_UNKNOWN_SEVERITY: str = "NOT_ASSESSED"  # consumer: ui_payload.SEVERITY_BANNER, app.py abstain block
_UNKNOWN_REMEDIATION: str = (
    "Check the probe and the sample line, repeat the gas reading on a warm engine, and add the fuel trims and stored DTCs."
)



_HEADLINE_MAX: int = 140  # consumer: comlab/schemas/response.py DiagnosticVerdict.display_headline max_length
_FAILURE_MODE_MAX: int = 280  # consumer: comlab/schemas/response.py FaultEnrichment.mechanical_failure_mode max_length


def _fit_text(text: str, limit: int) -> str:
    """T-AUD-1262: ``text`` cut to ``limit`` at the latest "; " or ", " that fits (else a space), plus " ..."."""
    if len(text) <= limit:
        return text
    room = limit - 4  # room for " ..."
    window = text[: room + 2]  # a separator may start at ``room``
    i = max(window.rfind("; "), window.rfind(", "))
    if i <= 0:
        i = text.rfind(" ", 0, room + 1)
    return (text[:i] if i > 0 else text[:room]) + " ..."


def _unknown_text(stored_codes: tuple[str, ...], open_signs: tuple[str, ...] = ()) -> tuple[str, str]:
    """T-AUD-1109: headline and advice when no rule fires. A stored code is named, never asked for again.

    T-AUD-1259: an open sign (``_open_signs``) that withheld the clean verdict is named too.
    """
    signs = ", ".join(open_signs)
    if not stored_codes:
        if not open_signs:
            return _UNKNOWN_NAME, _UNKNOWN_REMEDIATION
        return (
            f"{_UNKNOWN_NAME}, but the car reports {signs}",
            f"The car itself reports a fault ({signs}): read the codes and the monitor results and test what they "
            "name. Then repeat the gas reading on a warm engine.",
        )
    codes = ", ".join(stored_codes)
    also = f"; the car also reports {signs}" if open_signs else ""
    return (
        f"{_UNKNOWN_NAME}, but the ECU stored {codes}{also}",
        f"Start with the stored codes ({codes}): test the circuit or part that each code names. "
        "Then repeat the gas reading on a warm engine.",
    )


# T-COMA-1 (F-C1-7): a will_not_start session that no non_starter rule matches abstains with this verdict.
NON_STARTER_NO_RULE_CODE: str = "NS-NO-RULE"  # consumer: fault_atlas_router.py route() abstain "no_rule"
_NON_STARTER_NO_RULE_NAME: str = "Engine does not start: no non-start rule matches the inputs"
_NON_STARTER_NO_RULE_REMEDIATION: str = (
    "Read the stored DTCs and the freeze frame, then check fuel delivery, spark and crank sensing."
)

# Prune-attribution vocabulary (FT-3). These mirror the v1 prune contract the
# Jaeger analyser already consumes (fault_atlas_router.py:343-394 → prune_reason
# in {"horizon", "chemistry", "missing_evidence"}; consumer:
# 4DLabWired/_jaeger/analyse_failure_modes.py:_prune_event_buckets and
# extract_blueprint.py:_rule_pruned_events). REG-V2 has no horizon gate; it emits
# "chemistry" and "missing_evidence", plus "family_gate", "hardware_gate" and (T-AUD-111)
# "override" defined below. "gas_lab_state" matches the v1
# failed_gating_key for chemistry so the analyser buckets v1/v2 prunes alike.
_PRUNE_REASON_CHEMISTRY: str = "chemistry"  # consumer: analyse_failure_modes._prune_event_buckets
_PRUNE_REASON_MISSING_EVIDENCE: str = "missing_evidence"  # consumer: analyse_failure_modes._prune_event_buckets
_GATING_KEY_CHEMISTRY: str = "gas_lab_state"  # wiki: matches v1 chemistry prune key (L392)
_GATING_KEY_NO_EVIDENCE: str = "no_evidence_satisfied"  # firing-predicate (b) failure
_GATING_KEY_WEAK_SUPPORT: str = "weak_support_only"  # T-COMA-6: strict support failed on NORMAL_OPERATION
_PRUNE_REASON_OVERRIDE: str = "override"  # T-AUD-111: a C2-C9 branch of _score_rule suppressed a firing rule
_GATING_KEY_SIGNAL_PACK: str = "signal_pack_precedence"  # T-AUD-111
# T-COMA-1: the non_starter family gate prunes every other family for a will_not_start session.
_PRUNE_REASON_FAMILY_GATE: str = "family_gate"  # consumer: fault_atlas_router.py route() phase.prune span
_GATING_KEY_WILL_NOT_START: str = "engine_state:will_not_start"  # wiki: 07 RULE_LAB_SUPPRESSION
_PRUNE_REASON_HARDWARE_GATE: str = "hardware_gate"  # T-COMA-18 (F-C1-6); consumer: as _PRUNE_REASON_FAMILY_GATE
_GDI_PRECONDITION: str = "gdi_equipped: true"  # RM-004 (rules/rich_mixture.json)
_GATING_KEY_GDI: str = "precondition:gdi_equipped"
_GATING_KEY_NO_CATALYST: str = "has_catalyst:false"  # T-AUD-1093
_GATING_KEY_VPWR: str = "control_module_voltage_v:out_of_band"
_GATING_KEY_BLOCK_TEST: str = "block_test_passed:true"  # T-AUD-1281
# T-AUD-1127: OEM running ranges start at 12.5-13.1 V (GM RVC) and 12.6 V (GM, accessories off); 12.0 V is below all
_SUPPLY_LOW_V: float = 12.0
# T-AUD-1132: OV-001 DEFINITIVE row in labs/comlab/registry/rules/overheating.json (wiki: OBD_VOCABULARY §23.1)
_OVERHEAT_DEFINITIVE_C: float = 115.0
_RAIL_SIGN: str = "an ECU supply outside 12.0-15.0 V (check battery and charging)"
_BLOCK_TEST_SIGN: str = "a positive block test (combustion gases in the coolant)"  # T-AUD-1281
_QUALIFIER_RAIL_OUT_OF_BAND: str = "RAIL_OUT_OF_BAND"  # mirrors comlab/core/perception_contradiction.py:45

class ControlPlausibilityState(StrEnum):
    """C3 electrical-reference producer states for ECU/control fault scoring."""

    CONTROL_REFERENCE_FAULT = "CONTROL_REFERENCE_FAULT"


class SensorDynamicsState(StrEnum):
    """C6 dynamic sensor plausibility states for sensor/no-fault scoring."""

    O2_LAZY_OR_BIASED = "O2_LAZY_OR_BIASED"
    MAF_UNDERREAD = "MAF_UNDERREAD"
    SENSOR_HEALTH_UNPROVEN_ABSTAIN = "SENSOR_HEALTH_UNPROVEN_ABSTAIN"


class LeanRootCauseState(StrEnum):
    """C5 lean-condition root cause states for lean/vacuum leak scoring."""

    VACUUM_LEAK_TRIM_PATTERN = "VACUUM_LEAK_TRIM_PATTERN"
    FUEL_DELIVERY_SHORTFALL = "FUEL_DELIVERY_SHORTFALL"
    MAF_UNDERREAD = "MAF_UNDERREAD"
    SENSOR_HEALTH_UNPROVEN_ABSTAIN = "SENSOR_HEALTH_UNPROVEN_ABSTAIN"



class C4SignalState(StrEnum):
    """C4 exhaust-leak / lean-condition / sensor-bias states for C4 scoring."""

    LEAK = "LEAK"
    PERSIST_BIAS = "PERSIST_BIAS"
    PERSIST_LEAN = "PERSIST_LEAN"
    ABSTAIN = "ABSTAIN"

class HealthConfirmationState(StrEnum):
    """C9 health confirmation states for healthy-confirm / no-fault scoring."""

    SYSTEM_HEALTH_CONFIRMED = "SYSTEM_HEALTH_CONFIRMED"
    SENSOR_HEALTH_UNPROVEN_ABSTAIN = "SENSOR_HEALTH_UNPROVEN_ABSTAIN"

_CHEMISTRY_FAMILY_HINTS: dict[ChemistryState, frozenset[FaultFamily]] = {
    ChemistryState.RICH_MIXTURE: frozenset({FaultFamily.RICH_MIXTURE}),
    ChemistryState.LEAN_MIXTURE: frozenset({FaultFamily.LEAN_CONDITION}),
    ChemistryState.IGNITION_MISFIRE: frozenset({FaultFamily.MISFIRE}),
    ChemistryState.LEAN_MISFIRE: frozenset({FaultFamily.MISFIRE}),
    ChemistryState.RICH_MISFIRE: frozenset({FaultFamily.MISFIRE}),
    ChemistryState.EGR_DILUTION_MISFIRE: frozenset({FaultFamily.MISFIRE}),
    ChemistryState.EXHAUST_AIR_LEAK: frozenset({FaultFamily.EXHAUST_LEAK}),
    ChemistryState.EXHAUST_AIR_LEAK_UPSTREAM: frozenset({FaultFamily.EXHAUST_LEAK}),
    ChemistryState.CATALYST_NOT_LIGHTING_OFF: frozenset({FaultFamily.CATALYST_FAILURE}),
    ChemistryState.CATALYST_OVERWHELMED: frozenset({FaultFamily.CATALYST_FAILURE}),
    ChemistryState.INCOMPLETE_OXIDATION: frozenset({FaultFamily.CATALYST_FAILURE}),
    ChemistryState.O2_SENSOR_BIASED_LOW: frozenset({FaultFamily.SENSOR_FAULT}),
    ChemistryState.O2_SENSOR_BIASED_HIGH: frozenset({FaultFamily.SENSOR_FAULT}),
    ChemistryState.WORN_ENGINE: frozenset({FaultFamily.MECHANICAL_WEAR}),
    ChemistryState.FLAT_CAMSHAFT: frozenset({FaultFamily.MECHANICAL_WEAR}),
    ChemistryState.WORN_VALVE_SEALS: frozenset({FaultFamily.MECHANICAL_WEAR}),
    ChemistryState.WORN_PISTON_RINGS: frozenset({FaultFamily.MECHANICAL_WEAR}),
}

_DTC_ROUTING_TAG_FAMILY_HINTS: dict[DTCRoutingTag, frozenset[FaultFamily]] = {
    DTCRoutingTag.LEAN_HISTORY: frozenset({FaultFamily.LEAN_CONDITION}),
    DTCRoutingTag.RICH_HISTORY: frozenset({FaultFamily.RICH_MIXTURE}),
    DTCRoutingTag.MISFIRE_HISTORY: frozenset({FaultFamily.MISFIRE}),
    DTCRoutingTag.CYLINDER_FLUID_MISFIRE: frozenset({FaultFamily.MISFIRE}),
    DTCRoutingTag.CATALYST_HISTORY: frozenset({FaultFamily.CATALYST_FAILURE}),
    DTCRoutingTag.O2_HISTORY: frozenset({FaultFamily.SENSOR_FAULT}),
    DTCRoutingTag.VVT_HISTORY: frozenset({FaultFamily.CAM_TIMING}),
    DTCRoutingTag.ECU_INTERNAL_HISTORY: frozenset({FaultFamily.ECU_FAULT}),
}

# =============================================================================
# Local payload mirror (Pydantic, no COMLab imports — firewall)
# =============================================================================


class _Observation(BaseModel):
    """Tight projection of the sanitized payload.

    Carries ONLY the fields the 60 v2 rules consume. Missing data is
    represented as ``None``; any operator applied to ``None`` is unsatisfied
    (hard absence). No mirror of OrchestratorInboundRequest, GasLabPayload,
    or OBDLiveDataPayload — those live in COMLab and are imported nowhere.
    """

    model_config = ConfigDict(frozen=True, arbitrary_types_allowed=True)

    chemistry_state: ChemistryState | None = None
    dtcs: list[str] = Field(default_factory=list)
    pending_dtcs: list[str] = Field(default_factory=list)
    permanent_dtcs: list[str] = Field(default_factory=list)
    active_mil: bool | None = None
    dtc_routing_tags: list[DTCRoutingTag] = Field(default_factory=list)
    obd_pids: dict[str, float | None] = Field(default_factory=dict)
    trims_blocked: bool = False  # consumer: _trims_contradict_health
    high_idle_co: float | None = None  # consumer: _high_idle_signs (T-AUD-1263)
    high_idle_lambda: float | None = None  # consumer: _high_idle_signs (T-AUD-1263)


# =============================================================================
# PID resolver
# =============================================================================

# Mapping from v2 rule PID names to the (source, field) tuple in the sanitized
# payload. ``source`` is one of:
#   "gas"  → sanitized["gas_lab_output"][field]
#   "ff"   → sanitized["request"].dtc_lab_output.freeze_frame.<field>
#   "obd"  → sanitized["obd_live_data"][field]
#
# Grounded by ``grep "pid" registry/rules/*.json | sort -u`` — every distinct
# PID across the rule corpus has an entry below. _audit_pid_coverage() asserts
# this at shim construction; an un-resolvable pid raises with the rule_id.
_PID_DISPATCH: dict[str, tuple[tuple[str, str], ...]] = {
    # --- Gas-side (sanitized["gas_lab_output"]) ---
    "hc": (("gas", "gas_hc"),),  # wiki: GasLabPayload.gas_hc (ppm)
    "o2": (("gas", "gas_o2"),),  # wiki: GasLabPayload.gas_o2 (%)
    "co": (("gas", "gas_co"),),  # wiki: GasLabPayload.gas_co (%)
    "co2": (("gas", "gas_co2"),),  # wiki: GasLabPayload.gas_co2 (%)
    "nox": (("gas", "gas_nox"),),  # wiki: GasLabPayload.gas_nox (ppm)
    "high_idle_hc": (("gas", "high_idle_hc"),),  # wiki: gaslab/docs/DLD_GASLab.md §GasLabPayload; GasLabPayload.high_idle_hc (ppm)
    "lambda_chem": (("gas", "lambda_chem"),),  # wiki: gaslab/docs/DLD_GASLab.md §GasLabPayload; GasLabPayload.lambda_chem
    # T-AUD-1061: combustion λ (HC left out, >= lambda_chem); falls back to lambda_chem when a payload lacks it
    "lambda_combustion": (("gas", "lambda_combustion"), ("gas", "lambda_chem")),  # wiki: GasLabPayload.lambda_combustion
    # --- OBD live (sanitized["obd_live_data"]) ---
    "obd_lambda": (("obd", "normalized_obd_lambda"),),  # wiki: OBDLiveDataPayload.normalized_obd_lambda
    # --- C2 columns ---
    "stft_idle_pct": (("obd", "stft_idle_pct"),),
    "ltft_idle_pct": (("obd", "ltft_idle_pct"),),
    "stft_2500_pct": (("obd", "stft_2500_pct"),),
    "ltft_2500_pct": (("obd", "ltft_2500_pct"),),
    "catalyst_index_ratio": (("obd", "catalyst_index_ratio"),),
    "lambda_perception_delta": (("perception", "lambda_perception_delta"),),  # wiki: PerceptionContradictionResult.lambda_perception_delta — OBD λ − GASLab λ (signed)
    # --- C3 electrical-reference columns ---
    "koeo_map_baro_delta_kpa": (("obd", "koeo_map_baro_delta_kpa"),),
    "module_voltage_loaded_v": (("obd", "module_voltage_loaded_v"),),
    "dlc_signal_ground_drop_v": (("obd", "dlc_signal_ground_drop_v"),),
    "bidirectional_fuel_response_ok_bool": (("obd", "bidirectional_fuel_response_ok_bool"),),
    # --- C6 sensor-dynamics columns ---
    "mode06_o2_response_margin_pct": (("obd", "mode06_o2_response_margin_pct"),),
    "maf_actual_calc_delta_pct_idle": (("obd", "maf_actual_calc_delta_pct_idle"),),
    "maf_actual_calc_delta_pct_2500": (("obd", "maf_actual_calc_delta_pct_2500"),),
    "maf_gps_idle": (("obd", "maf_gps_idle"),),
    "maf_gps_2500": (("obd", "maf_gps_2500"),),
    "calc_airflow_gps_idle": (("obd", "calc_airflow_gps_idle"),),
    "calc_airflow_gps_2500": (("obd", "calc_airflow_gps_2500"),),
    # --- C5 lean-condition root cause columns ---
    "stft_load_pct": (("obd", "stft_load_pct"),),
    "ltft_load_pct": (("obd", "ltft_load_pct"),),
    "calc_load_wot_pct": (("obd", "calc_load_wot_pct"),),
    "fuel_rail_pressure_load_kpa": (("obd", "fuel_rail_pressure_load_kpa"),),
    "fuel_rail_pressure_desired_load_kpa": (("obd", "fuel_rail_pressure_desired_load_kpa"),),
    "wideband_lambda_wot": (("obd", "wideband_lambda_wot"),),
    # --- C4 signal pack columns ---
    "co2_idle_pct": (("obd", "co2_idle_pct"),),
    "tailpipe_o2_elevation_pct": (("obd", "tailpipe_o2_elevation_pct"),),
    "propane_trim_shift_pct": (("obd", "propane_trim_shift_pct"),),
    # --- C9 signal pack columns ---
    "readiness_supported_complete_bool": (("obd", "readiness_supported_complete_bool"),),
    "stored_dtc_count": (("obd", "stored_dtc_count"),),
    "pending_dtc_count": (("obd", "pending_dtc_count"),),
    "permanent_dtc_count": (("obd", "permanent_dtc_count"),),
    "mode06_min_margin_pct": (("obd", "mode06_min_margin_pct"),),
    "warmup_cycles_since_clear": (("obd", "warmup_cycles_since_clear"),),
    "miles_since_clear": (("obd", "miles_since_clear"),),
    "clear_counters_unsupported_bool": (("obd", "clear_counters_unsupported_bool"),),
    # --- Live-first / freeze-frame fallback (mirrors fault_atlas_router._PID_SOURCES) ---
    # Consumers: EF-001/002/003 GATING, lean_condition, misfire, rich_mixture,
    # vacuum_leak, catalyst_failure, exhaust_leak
    "shrtft1": (("obd", "shrtft1"), ("ff", "short_term_ft1")),
    "longft1": (("obd", "longft1"), ("ff", "long_term_ft1")),
    "shrtft2": (("obd", "shrtft2"),),
    "longft2": (("obd", "longft2"),),
    # Consumers: cam_timing, non_starter GATING
    "stft_b1": (("obd", "shrtft1"), ("ff", "short_term_ft1")),
    "ltft_b1": (("obd", "longft1"), ("ff", "long_term_ft1")),
    # T-AUD-801 (D10): live OBD coolant temp and MAF first, freeze-frame fallback.
    "ect_c": (("obd", "coolant_temp_c"), ("ff", "coolant_temp_c")),  # wiki: OBDLiveDataPayload.coolant_temp_c / FreezeFrameRecord.coolant_temp_c
    # --- Freeze-frame only (sanitized["request"].dtc_lab_output.freeze_frame) ---
    "map_kpa": (("ff", "manifold_pressure_kpa"),),  # wiki: FreezeFrameRecord.manifold_pressure_kpa
    "rpm": (("ff", "engine_rpm"),),  # wiki: FreezeFrameRecord.engine_rpm
    "o2_voltage": (("ff", "o2_voltage_b1s1"),),  # wiki: FreezeFrameRecord.o2_voltage_b1s1 (V)
    # Measured post-catalyst channel (OBDLiveDataPayload.downstream_o2_v). No FF fallback:
    # FreezeFrameRecord has no B1S2 voltage and the upstream B1S1 value must not score downstream evidence.
    "o2_downstream": (("obd", "downstream_o2_v"),),
    # T-AUD-393: freeze-frame MAF g/s per litre of decoded displacement; None when the displacement is unknown.
    "maf_per_litre": (("derived", "maf_per_litre"),),
    # T-AUD-408: (gas O2 - 0.5 %) x decoded cylinder count (S040); None when the count is unknown.
    "o2_rise_x_cylinders": (("derived", "o2_rise_x_cylinders"),),
}


def _withhold_invalid_gas(payload: dict[str, Any]) -> dict[str, Any]:
    """T-AUD-672 D7: an INVALID gas sample is a hard abstain gate for its channel (wiki 08 §FUSE σ source).

    Returns *payload* unchanged unless ``gas_lab_output.sample_validity == "INVALID"``; then a copy whose gas fields
    read by ``_PID_DISPATCH`` are ``None``. ``chemical_state`` and ``sample_validity`` stay, so the
    SAMPLE_INVALID-gated rules still evaluate (T-AUD-672 D6). Only ``invalid_input`` rules see the raw values.
    """
    gas = payload.get("gas_lab_output") or {}
    if gas.get("sample_validity") != "INVALID":
        return payload
    gas_fields = {field for chain in _PID_DISPATCH.values() for source, field in chain if source == "gas"}
    return {**payload, "gas_lab_output": {k: (None if k in gas_fields else v) for k, v in gas.items()}}


def _resolve_pid_from_payload(payload: dict[str, Any], pid_name: str) -> float | None:
    """Look up a v2 rule's PID in the sanitized payload. Returns ``None`` when
    the field is absent — any operator on ``None`` is unsatisfied (hard absence).

    Each PID maps to a fallback chain of ``(source, field)`` pairs tried in
    order.  The first source that yields a non-``None`` float wins.
    """
    chain = _PID_DISPATCH.get(pid_name)
    if chain is None:
        return None
    for source, field in chain:
        val = _resolve_single_source(payload, source, field)
        if val is not None:
            return val
    return None


_GATED_LIVE_TRIMS = frozenset({
    "shrtft1", "longft1", "shrtft2", "longft2",
    # T-AUD-672 D9: the workshop trim channels are live trims too (CHARTER B5; wiki 07_pipeline_stages.md:88-89).
    "stft_idle_pct", "ltft_idle_pct", "stft_2500_pct", "ltft_2500_pct", "stft_load_pct", "ltft_load_pct",
})


_FF_TRIM_FIELDS = frozenset({"short_term_ft1", "long_term_ft1"})
# Equals OBDLab ECT_WARM_THRESHOLD (OBDLab_KG_Wiki §9); comlab does not import obdlab.
_FF_WARM_ECT_C = 75.0  # T-AUD-672 D8: was 70.0; OBDLab analytics_preconditions.py ECT_WARM_THRESHOLD = 75


def _ff_cold(ff: dict[str, Any]) -> bool:
    """True when the freeze frame carries a ``coolant_temp_c`` below the warm threshold."""
    ect = ff.get("coolant_temp_c")
    if ect is None:
        return False
    try:
        return float(ect) < _FF_WARM_ECT_C
    except (TypeError, ValueError):
        return False


def _perception_guarded(pr: Any) -> bool:
    """T-AUD-397: True when the perception detector suppressed its comparison.

    The detector's reason: "deeply abnormal gas chemistry invalidates the sensor-bias comparison",
    so a guarded delta is absent evidence, not a score.
    """
    if isinstance(pr, dict):
        return bool(pr.get("guard_suppressed", False))
    return bool(getattr(pr, "guard_suppressed", False))


_OPEN_LOOP_STATUSES = frozenset({"OL", "OL_DRIVE", "OL_FAULT"})  # wiki: DTC_VOCABULARY §8 FuelSystemStatus


def _open_loop(block: dict[str, Any]) -> bool:
    """F-C1-8 (T-COMA-13): True when the block reports an open fuel loop; its trims then carry no O2 feedback."""
    status = block.get("fuel_system_status")
    if status is None:
        return False
    return str(getattr(status, "value", status)) in _OPEN_LOOP_STATUSES


def _trims_blocked(obd: dict[str, Any]) -> bool:
    """True when ``obd_live_data`` carries a ``trim_analytics_gate`` other than VALID."""
    gate = obd.get("trim_analytics_gate")
    if gate is None:
        return False
    return str(getattr(gate, "value", gate)) != "VALID"


def _resolve_single_source(payload: dict[str, Any], source: str, field: str) -> float | None:
    """Resolve a single (source, field) pair to ``float | None``."""
    if source == "gas":
        gas = payload.get("gas_lab_output") or {}
        val = gas.get(field)
    elif source == "obd":
        obd = payload.get("obd_live_data") or {}
        # Trim analytics blocked upstream are not used (COMLab_BDD.md); OBDLab's
        # trim_analytics_gate "Suppresses trim findings when blocked"
        # (OBD_VOCABULARY.md). Only the live trims are gated: the "ff" source is the
        # ECU's own snapshot and keeps the fallback.
        if field in _GATED_LIVE_TRIMS and (_trims_blocked(obd) or _open_loop(obd)):
            return None
        val = obd.get(field)
    elif source == "perception":
        pr = payload.get("perception_result")
        if pr is None:
            return None
        if _perception_guarded(pr):
            return None
        if hasattr(pr, field):
            val = getattr(pr, field)
        elif isinstance(pr, dict):
            val = pr.get(field)
        else:
            return None
    elif source == "ff":
        dtc = payload.get("dtc_lab_output") or {}
        ff = dtc.get("freeze_frame") or {}
        # Trims captured on a cold engine or in a reported open loop are not scored (F-C1-8).
        if field in _FF_TRIM_FIELDS and (_ff_cold(ff) or _open_loop(ff)):
            return None
        val = ff.get(field)
    elif source == "derived":
        return _resolve_derived(payload, field)
    else:  # pragma: no cover — _PID_DISPATCH is closed
        return None
    if val is None:
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _maf_per_litre(
    maf_gps: float | None, displacement_l: float | None, rpm: float | None, ect_c: float | None
) -> float | None:
    """T-AUD-393: MAF g/s per litre of displacement; ``None`` when an input is unknown or the litres are not > 0.

    T-AUD-394: the OEM idle specs hold at warm idle only (P1: rpm <= 1100, ECT >= 70 °C). Off warm idle the ratio
    means nothing, so it is ``None`` and the MAF leg abstains.
    """
    if maf_gps is None or displacement_l is None or rpm is None or ect_c is None or displacement_l <= 0.0:
        return None
    # T-AUD-826: wiki: OBDLab_KG_Wiki.md §Stabilised Idle (SI) 650-900 RPM, warm; below 650 (engine off) abstain.
    if rpm < 650.0 or rpm > 1100.0 or ect_c < 70.0:
        return None
    return maf_gps / displacement_l


def _o2_rise_x_cylinders(o2: float | None, cylinders: int | None) -> float | None:
    """T-AUD-408: (o2 - 0.5) x cylinders; ``None`` when either input is unknown or cylinders < 2.

    S040: one dead cylinder adds 21 % divided by the cylinder count, added to the normal 0.5 %.
    """
    if o2 is None or cylinders is None or cylinders < 2:
        return None
    return (o2 - 0.5) * cylinders


def _resolve_derived(payload: dict[str, Any], field: str) -> float | None:
    """Resolve a pid computed from other payload values: ``maf_per_litre`` (T-AUD-393) and
    ``o2_rise_x_cylinders`` (T-AUD-408). No default litre or cylinder count: unknown stays ``None``."""
    if field == "o2_rise_x_cylinders":
        # Never ``cylinder_count``: that field carries wired's ``or 4`` default.
        cylinders = (payload.get("metadata") or {}).get("cylinder_count_decoded")
        return _o2_rise_x_cylinders(_resolve_pid_from_payload(payload, "o2"), cylinders)
    if field != "maf_per_litre":
        return None
    litres = (payload.get("metadata") or {}).get("engine_displacement_liters")
    displacement = float(litres) if litres is not None else None
    return _maf_per_litre(
        _resolve_single_source(payload, "ff", "maf_gps"),
        displacement,
        _resolve_single_source(payload, "ff", "engine_rpm"),
        _resolve_single_source(payload, "ff", "coolant_temp_c"),
    )


# =============================================================================
# Loader
# =============================================================================


def _load_all_rulesets(
    rules_dir: Path,
    expected_files: frozenset[str] | None = _EXPECTED_RULE_FILES,
) -> list[Rule]:
    """Load and validate rule files; return the flattened rule list.

    Default behaviour requires every file in ``_EXPECTED_RULE_FILES`` to be
    present (the production invariant: the shim refuses to operate against a
    partial registry). Pass ``expected_files=None`` to instead glob every
    ``*.json`` in ``rules_dir`` — this mode exists for synthetic ``tmp_path``
    test fixtures that author a minimal rule set; **do not** use it in
    production code.

    Raises ``FileNotFoundError`` for missing files, ``json.JSONDecodeError`` for
    malformed JSON, or ``pydantic.ValidationError`` for schema-invalid content.
    Each error message includes the offending file path.
    """
    if not rules_dir.is_dir():
        raise FileNotFoundError(f"Rules directory does not exist: {rules_dir}")

    if expected_files is None:
        filenames: list[str] = sorted(p.name for p in rules_dir.glob("*.json"))
    else:
        filenames = sorted(expected_files)

    rules: list[Rule] = []
    for filename in filenames:
        path = rules_dir / filename
        if not path.is_file():
            raise FileNotFoundError(
                f"Required rule file missing: {path} (expected one of the 16 "
                f"REG-V2 family files)"
            )
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise json.JSONDecodeError(
                f"Malformed JSON in {path}: {exc.msg}", exc.doc, exc.pos
            ) from exc
        try:
            ruleset = RuleSet.model_validate(data)
        except ValidationError as exc:
            raise ValidationError.from_exception_data(
                title=f"Schema validation failed for {path}",
                line_errors=exc.errors(),  # type: ignore[arg-type]
            ) from exc
        rules.extend(ruleset.rules)
    return rules


def _audit_pid_coverage(rules: list[Rule]) -> None:
    """Walk every OBDEvidence across all rules; assert every PID is in the
    dispatch table. Fail-fast beats silent None during evaluation.
    """
    missing: list[tuple[str, str]] = []
    for rule in rules:
        for ev in rule.obd_evidence:
            if ev.pid not in _PID_DISPATCH:
                missing.append((rule.rule_id, ev.pid))
    if missing:
        details = ", ".join(f"{rid}:{pid}" for rid, pid in missing)
        raise ValueError(
            f"OBD PID(s) referenced by rules but not in _PID_DISPATCH: {details}. "
            f"Add the mapping to registry/integration_shim.py:_PID_DISPATCH."
        )


# =============================================================================
# Observation projection
# =============================================================================


def _build_observation(payload: dict[str, Any]) -> _Observation:
    """Project the sanitized dict into the tight ``_Observation`` mirror.

    Hard-absence rules:
      - ``chemistry_state`` is ``None`` when ``gas_lab_output`` is missing, when
        ``sample_validity == "INVALID"`` (except ``SAMPLE_INVALID`` itself, which the SAMPLE_INVALID-gated
        rules EF-005, MF-006 and RM-003 read; T-AUD-672 D6), when ``chemical_state`` is not a
        recognised ``ChemistryState`` member, or when it is ``UNCLASSIFIED``
        (no fault box decided the reading; T-AUD-370).
      - ``dtcs`` is ``[]`` when ``dtc_lab_output.confirmed_dtcs`` is missing.
      - ``pending_dtcs`` is ``[]`` when ``dtc_lab_output.pending_dtcs`` is missing.
      - ``permanent_dtcs`` is ``[]`` when ``dtc_lab_output.permanent_dtcs`` is missing.
      - ``active_mil`` is ``None`` when ``dtc_lab_output.active_mil`` is missing.
      - ``obd_pids`` is pre-resolved via ``_resolve_pid_from_payload`` for every
        PID in the dispatch table.
    """
    gas = payload.get("gas_lab_output") or {}
    chem_raw = gas.get("chemical_state")
    sample_validity = gas.get("sample_validity")
    chemistry_state: ChemistryState | None = None
    if chem_raw is not None and (sample_validity != "INVALID" or chem_raw == ChemistryState.SAMPLE_INVALID.value):
        try:
            chemistry_state = ChemistryState(chem_raw)
        except ValueError:
            chemistry_state = None
        if chemistry_state is ChemistryState.UNCLASSIFIED:
            chemistry_state = None

    dtc = payload.get("dtc_lab_output") or {}
    dtcs = list(dtc.get("confirmed_dtcs") or [])
    pending_dtcs = list(dtc.get("pending_dtcs") or [])
    permanent_dtcs = list(dtc.get("permanent_dtcs") or [])
    active_mil_raw = dtc.get("active_mil")
    active_mil = None if active_mil_raw is None else bool(active_mil_raw)
    dtc_routing_tags = _coerce_dtc_routing_tags(dtc.get("routing_tags") or [])

    obd_pids: dict[str, float | None] = {
        pid: _resolve_pid_from_payload(payload, pid) for pid in _PID_DISPATCH
    }
    obd = payload.get("obd_live_data")
    trims_blocked = isinstance(obd, dict) and bool(obd) and (_trims_blocked(obd) or _open_loop(obd))
    gas_valid = sample_validity != "INVALID"
    high_idle_co = _resolve_single_source(payload, "gas", "high_idle_co") if gas_valid else None
    high_idle_lambda = _resolve_single_source(payload, "gas", "high_idle_lambda") if gas_valid else None

    return _Observation(
        chemistry_state=chemistry_state,
        dtcs=dtcs,
        pending_dtcs=pending_dtcs,
        permanent_dtcs=permanent_dtcs,
        active_mil=active_mil,
        dtc_routing_tags=dtc_routing_tags,
        obd_pids=obd_pids,
        trims_blocked=trims_blocked,
        high_idle_co=high_idle_co,
        high_idle_lambda=high_idle_lambda,
    )


def _coerce_dtc_routing_tags(raw_tags: list[Any]) -> list[DTCRoutingTag]:
    """Coerce existing DTCLab routing tags into the registry enum mirror.

    Unknown strings are ignored: REG-V2 should use valid tag signal when it is
    present, but malformed tags must not create a new failure mode in the shim.
    """
    tags: list[DTCRoutingTag] = []
    for raw in raw_tags:
        if isinstance(raw, DTCRoutingTag):
            tags.append(raw)
            continue
        try:
            tags.append(DTCRoutingTag(str(raw)))
        except ValueError:
            continue
    return tags


# =============================================================================
# Evidence evaluators
# =============================================================================


def _check_chemistry_evidence(ev: ChemistryEvidence, obs: _Observation) -> bool:
    """A chemistry evidence row is satisfied iff the observed chemistry equals
    ``ev.state``. Missing chemistry (``None``) is never satisfied — hard absence.
    """
    return obs.chemistry_state is not None and obs.chemistry_state == ev.state


def _check_obd_evidence(ev: OBDEvidence, obs: _Observation) -> bool:
    """An OBD evidence row is satisfied iff the resolved PID value satisfies
    the operator. Missing PID (``None``) is hard absence: not satisfied, unless
    the row is an ``absent_ok`` exclusion (T-AUD-923), which a missing PID satisfies.
    """
    val = obs.obd_pids.get(ev.pid)
    if val is None:
        return ev.absent_ok
    if ev.operator == "lt":
        return ev.value is not None and val < ev.value
    if ev.operator == "le":
        return ev.value is not None and val <= ev.value
    if ev.operator == "gt":
        return ev.value is not None and val > ev.value
    if ev.operator == "ge":
        return ev.value is not None and val >= ev.value
    if ev.operator == "eq":
        return ev.value is not None and val == ev.value
    if ev.operator == "in_range":
        if ev.range_low is None or ev.range_high is None:
            return False
        return ev.range_low <= val <= ev.range_high
    return False  # pragma: no cover — Literal is closed


def _check_dtc_evidence(ev: DTCEvidence, obs: _Observation) -> bool:
    """A DTC evidence row is satisfied per its strategy:
      ``any_match``    — at least one of ``ev.dtc_codes`` is in the confirmed or permanent codes
      ``all_match``    — every code in ``ev.dtc_codes`` is in the confirmed or permanent codes
      ``none_present`` — none of ``ev.dtc_codes`` appears in the confirmed or permanent codes
      ``only_codes``   — every code in the confirmed or permanent codes is in ``ev.dtc_codes`` (an empty list means no confirmed or permanent DTC)
    """
    observed = set(obs.dtcs) | set(obs.permanent_dtcs)  # T-AUD-1186: a permanent code is a stored fault
    expected = set(ev.dtc_codes)
    if ev.strategy == "any_match":
        return bool(expected & observed)
    if ev.strategy == "all_match":
        return expected.issubset(observed)
    if ev.strategy == "none_present":
        return not (expected & observed)
    if ev.strategy == "only_codes":
        return observed.issubset(expected)
    return False  # pragma: no cover — Literal is closed


def _gating_passes(rule: Rule, obs: _Observation) -> bool:
    """All GATING-tier evidence rows (across chemistry/OBD/DTC) must be satisfied.
    Any unsatisfied GATING → rule does not fire.
    """
    for ev in rule.chemistry_evidence:
        if ev.tier == EvidenceTier.GATING and not _check_chemistry_evidence(ev, obs):
            return False
    for obd_ev in rule.obd_evidence:
        if obd_ev.tier == EvidenceTier.GATING and not _check_obd_evidence(obd_ev, obs):
            return False
    for dtc_ev in rule.dtc_evidence:
        if dtc_ev.tier == EvidenceTier.GATING and not _check_dtc_evidence(dtc_ev, obs):
            return False
    return True


# =============================================================================
# Scorer
# =============================================================================


def _c3_ef_gates(obs: _Observation) -> dict[str, bool]:
    """T-AUD-1001: each C3 Scenario-1 gate keyed by the EF rule it names (lean -> EF-001, rich -> EF-002, processor -> EF-003)."""
    koeo_map_baro_delta = obs.obd_pids.get("koeo_map_baro_delta_kpa")
    module_voltage_loaded = obs.obd_pids.get("module_voltage_loaded_v")
    dlc_signal_ground_drop = obs.obd_pids.get("dlc_signal_ground_drop_v")
    bidirectional_response = obs.obd_pids.get("bidirectional_fuel_response_ok_bool")

    lean_bias_reference_fault = dlc_signal_ground_drop is not None and dlc_signal_ground_drop > 0.20
    rich_bias_reference_fault = koeo_map_baro_delta is not None and koeo_map_baro_delta >= 5.0
    processor_reference_fault = (
        bidirectional_response is not None
        and bidirectional_response == 0.0
        and module_voltage_loaded is not None
        and module_voltage_loaded < 12.0
    )
    return {"EF-001": lean_bias_reference_fault, "EF-002": rich_bias_reference_fault, "EF-003": processor_reference_fault}


def _control_plausibility_state(obs: _Observation) -> ControlPlausibilityState | None:
    """Return the C3 Scenario-1 electrical-reference state, or ``None`` when gates are quiet."""
    if any(_c3_ef_gates(obs).values()):
        return ControlPlausibilityState.CONTROL_REFERENCE_FAULT
    return None


def _sensor_dynamics_state(obs: _Observation) -> SensorDynamicsState | None:
    """Return the C6 dynamic sensor state, or ``None`` when no C6 columns are present."""
    mode06_margin = obs.obd_pids.get("mode06_o2_response_margin_pct")
    maf_delta_idle = obs.obd_pids.get("maf_actual_calc_delta_pct_idle")
    maf_delta_2500 = obs.obd_pids.get("maf_actual_calc_delta_pct_2500")
    maf_gps_idle = obs.obd_pids.get("maf_gps_idle")
    maf_gps_2500 = obs.obd_pids.get("maf_gps_2500")
    calc_airflow_gps_idle = obs.obd_pids.get("calc_airflow_gps_idle")
    calc_airflow_gps_2500 = obs.obd_pids.get("calc_airflow_gps_2500")

    has_c6_data = any(
        value is not None
        for value in (
            mode06_margin,
            maf_delta_idle,
            maf_delta_2500,
            maf_gps_idle,
            maf_gps_2500,
            calc_airflow_gps_idle,
            calc_airflow_gps_2500,
        )
    )
    if not has_c6_data:
        return None
    if mode06_margin is not None and mode06_margin <= 10.0:
        return SensorDynamicsState.O2_LAZY_OR_BIASED
    if (
        maf_delta_idle is None
        and maf_gps_idle is not None
        and calc_airflow_gps_idle is not None
        and calc_airflow_gps_idle > 0
    ):
        maf_delta_idle = (maf_gps_idle - calc_airflow_gps_idle) / calc_airflow_gps_idle * 100.0
    if (
        maf_delta_2500 is None
        and maf_gps_2500 is not None
        and calc_airflow_gps_2500 is not None
        and calc_airflow_gps_2500 > 0
    ):
        maf_delta_2500 = (maf_gps_2500 - calc_airflow_gps_2500) / calc_airflow_gps_2500 * 100.0
    if (
        maf_delta_idle is not None
        and maf_delta_2500 is not None
        and maf_delta_idle <= -15.0
        and maf_delta_2500 <= -15.0
    ):
        return SensorDynamicsState.MAF_UNDERREAD
    return SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def _lean_root_cause_state(obs: _Observation) -> LeanRootCauseState | None:
    """Return the C5 lean root cause state, or ``None`` when no C5 columns are present."""
    stft_idle = obs.obd_pids.get("stft_idle_pct")
    ltft_idle = obs.obd_pids.get("ltft_idle_pct")
    stft_2500 = obs.obd_pids.get("stft_2500_pct")
    ltft_2500 = obs.obd_pids.get("ltft_2500_pct")

    stft_load = obs.obd_pids.get("stft_load_pct")
    ltft_load = obs.obd_pids.get("ltft_load_pct")
    calc_load = obs.obd_pids.get("calc_load_wot_pct")
    w_lambda = obs.obd_pids.get("wideband_lambda_wot")
    pressure = obs.obd_pids.get("fuel_rail_pressure_load_kpa")
    desired = obs.obd_pids.get("fuel_rail_pressure_desired_load_kpa")

    # T-AUD-672 D5: None only when all ten C5 columns are absent (a WOT-only test still has C5 evidence).
    if all(
        v is None
        for v in (stft_idle, ltft_idle, stft_2500, ltft_2500, stft_load, ltft_load, calc_load, w_lambda, pressure, desired)
    ):
        return None

    # 1. VACUUM_LEAK_TRIM_PATTERN
    if stft_idle is not None and ltft_idle is not None and stft_2500 is not None and ltft_2500 is not None:
        tft_idle = stft_idle + ltft_idle
        tft_2500 = stft_2500 + ltft_2500
        if tft_idle >= 15.0 and tft_2500 <= 10.0 and (tft_idle - tft_2500) >= 15.0:
            return LeanRootCauseState.VACUUM_LEAK_TRIM_PATTERN

    # 2. FUEL_DELIVERY_SHORTFALL (S037 P008A: actual below 75 % of desired; T-AUD-329)
    if w_lambda is not None and pressure is not None and desired is not None:
        if w_lambda > 1.05 and pressure < 0.75 * desired:
            return LeanRootCauseState.FUEL_DELIVERY_SHORTFALL

    # 3. MAF_UNDERREAD
    if calc_load is not None and stft_load is not None and ltft_load is not None:
        tft_load = stft_load + ltft_load
        if calc_load < 80.0 and tft_load > 0.0:
            return LeanRootCauseState.MAF_UNDERREAD

    return LeanRootCauseState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def _c4_signal_state(obs: _Observation) -> C4SignalState | None:
    """Return the C4 signal state, or ``None`` when C4 columns are completely absent."""
    stft_idle = obs.obd_pids.get("stft_idle_pct")
    stft_2500 = obs.obd_pids.get("stft_2500_pct")
    co2_val = obs.obd_pids.get("co2_idle_pct")
    o2_elev_val = obs.obd_pids.get("tailpipe_o2_elevation_pct")
    propane_val = obs.obd_pids.get("propane_trim_shift_pct")

    # Check if we have any C4 data (either computed delta_stft or any of the 4 new columns)
    delta_stft_computed = (stft_2500 - stft_idle) if (stft_idle is not None and stft_2500 is not None) else None

    # C4 distinct columns are the newly added gas/oxygen columns.
    # If they are completely absent, this is a non-C4 case.
    has_c4_distinct_data = any(
        x is not None
        for x in (co2_val, o2_elev_val, propane_val)  # T-AUD-672 D4: downstream_o2_v is read by no C4 check (T-AUD-327)
    )
    if not has_c4_distinct_data:
        return None

    delta_stft = delta_stft_computed if delta_stft_computed is not None else 0.0
    co2 = co2_val if co2_val is not None else 15.0
    o2_elev = o2_elev_val if o2_elev_val is not None else 0.0

    is_leak = (delta_stft <= -8.0) or (co2 < 12.0) or (o2_elev > 2.5)
    if is_leak:
        return C4SignalState.LEAK

    # Propane enrichment response decides bias vs real lean; no fixed downstream O2 voltage gate (T-AUD-327, S037/S024).
    is_bias = propane_val is not None and propane_val > -15.0
    is_lean = propane_val is not None and propane_val <= -15.0

    if is_bias:
        return C4SignalState.PERSIST_BIAS
    if is_lean:
        return C4SignalState.PERSIST_LEAN

    return C4SignalState.ABSTAIN


def _health_confirmation_state(obs: _Observation) -> HealthConfirmationState | None:
    """Return the C9 health confirmation state, or ``None`` when no C9 columns are present."""
    readiness = obs.obd_pids.get("readiness_supported_complete_bool")
    stored_dtc = obs.obd_pids.get("stored_dtc_count")
    pending_dtc = obs.obd_pids.get("pending_dtc_count")
    permanent_dtc = obs.obd_pids.get("permanent_dtc_count")
    mode06_margin = obs.obd_pids.get("mode06_min_margin_pct")
    warmup_cycles = obs.obd_pids.get("warmup_cycles_since_clear")
    miles = obs.obd_pids.get("miles_since_clear")
    counters_unsupported = obs.obd_pids.get("clear_counters_unsupported_bool")

    if (
        readiness is None
        and stored_dtc is None
        and pending_dtc is None
        and permanent_dtc is None
        and mode06_margin is None
        and warmup_cycles is None
        and miles is None
    ):
        return None

    # T-AUD-792: a confirmed, pending or permanent DTC, or the MIL on, never confirms health (the counters can read 0).
    if obs.dtcs or obs.pending_dtcs or obs.permanent_dtcs or obs.active_mil is True:
        return HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN

    # Readiness supported and complete must be True, DTCs must be 0, margin >= 10.0,
    # warmup >= 5, miles >= 200.0, and trims must be healthy and stable.
    # The 5 / 200 counters are a heuristic (RULING_T-AUD-263): CARB uses them, OR-joined, for heavy-duty trucks only;
    # no light-duty rule sets them. AND is kept because it errs toward abstain.
    # A car without PIDs $30/$31 (RULING_T-AUD-265) skips them only when the technician says so and both are empty;
    # entered counter values always win over the flag.
    counters_ok = (warmup_cycles is not None and warmup_cycles >= 5 and miles is not None and miles >= 200.0) or (
        counters_unsupported in (True, 1.0) and warmup_cycles is None and miles is None
    )
    stft_idle = obs.obd_pids.get("stft_idle_pct")
    ltft_idle = obs.obd_pids.get("ltft_idle_pct")
    stft_2500 = obs.obd_pids.get("stft_2500_pct")
    ltft_2500 = obs.obd_pids.get("ltft_2500_pct")

    if (
        readiness in (True, 1.0)
        and stored_dtc == 0
        and pending_dtc == 0
        and permanent_dtc == 0
        and mode06_margin is not None
        and mode06_margin >= 10.0
        and counters_ok
        and stft_idle is not None
        and abs(stft_idle) <= 5.0
        and ltft_idle is not None
        and abs(ltft_idle) <= 7.0
        and stft_2500 is not None
        and abs(stft_2500) <= 5.0
        and ltft_2500 is not None
        and abs(ltft_2500) <= 7.0
    ):
        tft_idle = stft_idle + ltft_idle
        tft_2500 = stft_2500 + ltft_2500
        trim_delta = abs(tft_idle - tft_2500)
        if trim_delta <= 5.0:
            return HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED

    return HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


# T-AUD-1085: rules whose fault leaves lean exhaust gas. LC-004/LC-005 are NOx states, not lean gas.
_LEAN_GAS_RULES = frozenset({"LC-001", "LC-002", "LC-003", "VL-001", "VL-002", "VL-003", "MF-002"})


# T-AUD-1100: rules whose fault leaves rich exhaust gas. RM-003 reads an invalid sample; RM-005/RM-006 gate on their own state.
_RICH_GAS_RULES = frozenset({"RM-001", "RM-002", "RM-004", "MF-003"})


# T-AUD-1104: rules that name one fault inside a wider gas state. The state alone is not that fault, so one of the
# rule's own DEFINITIVE gas rows must be met too (CT-008: HC 250-300 ppm or CO2 below 12 %).
# T-AUD-1105: MW-001 (worn rings, HC from 200 ppm); idle HC of real ring wear can be lower when it climbs at 2500 rpm.
_OWN_ROW_RULES = frozenset({"CT-008", "MW-001"})

# T-AUD-1137: rules whose stored DTC alone names no located fault without chemistry or OBD signal evidence.
# T-AUD-1279: LC-001, EL-001 and MF-002 take P0171/P0174 as SUGGESTIVE; the code alone names no located cause.
_CODE_ALONE_NOT_ENOUGH: frozenset[str] = frozenset({"EL-001", "EL-002", "LC-001", "LC-003", "MF-002"})

_CAM_GAS_STATES = frozenset(
    {
        ChemistryState.CAM_TIMING_RETARDED_MAF,
        ChemistryState.CAM_TIMING_RETARDED_MAP,
        ChemistryState.CAM_TIMING_ADVANCED,
        ChemistryState.CAM_TIMING_DIRECTION_UNKNOWN,
    }
)


def _rich_side(obs: _Observation) -> bool:
    """T-AUD-588: gaslab lambda_chem below 0.98 (rich of the healthy window 0.98-1.02) contradicts a lean-gas rule."""
    lambda_chem = obs.obd_pids.get("lambda_chem")
    return lambda_chem is not None and lambda_chem < 0.98


def _lean_side(obs: _Observation) -> bool:
    """T-AUD-1098: gaslab lambda_chem above 1.02 (lean of the healthy window 0.98-1.02), the mirror of ``_rich_side``."""
    lambda_chem = obs.obd_pids.get("lambda_chem")
    return lambda_chem is not None and lambda_chem > 1.02


def _ecu_reads_lean(obs: _Observation) -> bool:
    """T-AUD-1101: the ECU adds fuel (a live trim at or past +10 %, the LC-001 edge) or stores P0171/P0174."""
    trims = (obs.obd_pids.get(pid) for pid in ("longft1", "shrtft1", "longft2", "shrtft2"))
    return any(v is not None and v >= 10.0 for v in trims) or bool({"P0171", "P0174"} & set(obs.dtcs))


def _hc_climbs(obs: _Observation) -> bool:
    """T-AUD-1105: HC at 2500 rpm above the idle HC, the worn-ring pattern (gaslab BDD, GAS_WIKI 7.22)."""
    idle, high = obs.obd_pids.get("hc"), obs.obd_pids.get("high_idle_hc")
    return idle is not None and high is not None and high > idle


_GROSS_MISFIRE_HC_PPM = 1000.0  # the gaslab HC_IGNITION_MISFIRE_FLOOR (GAS_VOCABULARY 10.1)


def _gross_misfire_hc(obs: _Observation) -> bool:
    """T-AUD-1095: idle HC at or above the gross-misfire floor."""
    hc = obs.obd_pids.get("hc")
    return hc is not None and hc >= _GROSS_MISFIRE_HC_PPM


def _misfire_gas(rule: Rule, obs: _Observation) -> bool:
    """T-AUD-1095: a dead cylinder pumps out its fuel and its air, so HC and O2 rise together.

    High HC alone is also rich gas, a worn engine or a car without a catalyst; high O2 alone is also lean gas or an
    exhaust leak. Only HC at the gross-misfire floor speaks for itself (an EGR-diluted misfire keeps O2 low).
    """
    if _gross_misfire_hc(obs):
        return True
    return all(_check_obd_evidence(e, obs) for e in rule.obd_evidence)


def _override_boost(rule: Rule, obs: _Observation) -> float | None:
    """Return the C2-C9 override score: the raw score + 0.10, clamped at 1.0.

    This is the ranking score. The reported score is capped by ``_report_cap`` (T-AUD-364).

    The override never fires a rule whose GATING DTC row fails (T-AUD-110): a code that must be present or absent
    is a hard exclusion, such as the O2 circuit DTC on SF-001/SF-002 (T-AUD-108). Chemistry and OBD GATING rows
    stay overridable: the signal-pack state is newer evidence than those rows. Under C5 a failing OBD GATING row
    blocks the boost (T-AUD-1055), because the trim pattern does not measure MAP. When the rule's own rows do not
    make it fire, the boost starts at ``base_weight``.
    """
    if any(ev.tier == EvidenceTier.GATING and not _check_dtc_evidence(ev, obs) for ev in rule.dtc_evidence):
        return None
    raw_score = _score_rule_raw(rule, obs)
    score_to_boost = raw_score if raw_score is not None else rule.base_weight
    return min(score_to_boost + 0.10, 1.0)


def lift_cap(pre_lift: float, ceiling: float | None) -> float:
    """T-AUD-364: the most a post-engine lift may report: ``max(pre_lift, ceiling)``, 1.0 when there is no ceiling.

    A lift never lowers a score, so a pre-lift score above the ceiling stays. Defensive only (T-AUD-1008): on a
    valid rule the pre-lift is at most the ceiling (``_score_rule_raw`` returns ``min(score, ceiling)`` and T-AUD-869
    rejects base_weight above the ceiling), so ``_report_cap`` returns the ceiling.
    """
    return max(pre_lift, ceiling if ceiling is not None else _CONFIDENCE_HARD_CAP)


def _report_cap(rule: Rule, obs: _Observation) -> float:
    """T-AUD-364: the report cap of a scored rule; its pre-lift score is what ``_override_boost`` starts from."""
    raw_score = _score_rule_raw(rule, obs)
    return lift_cap(raw_score if raw_score is not None else rule.base_weight, rule.confidence_ceiling)


def _has_own_strong_evidence(rule: Rule, obs: _Observation) -> bool:
    """T-AUD-568: True when a DEFINITIVE chemistry/OBD row or a positive (any_match/all_match) DTC row is satisfied.

    A satisfied ``none_present`` or ``only_codes`` DTC row is an exclusion, not evidence, so it does not count.
    T-AUD-577: a pending (Mode $07) code counts here only, never as general DTC evidence.
    """
    if any(e.tier == EvidenceTier.DEFINITIVE and _check_chemistry_evidence(e, obs) for e in rule.chemistry_evidence):
        return True
    if any(e.tier == EvidenceTier.DEFINITIVE and _check_obd_evidence(e, obs) for e in rule.obd_evidence):
        return True
    with_pending = obs.model_copy(update={"dtcs": [*obs.dtcs, *obs.pending_dtcs]})
    return any(
        e.strategy in ("any_match", "all_match") and _check_dtc_evidence(e, with_pending) for e in rule.dtc_evidence
    )


def _trims_contradict_health(obs: _Observation) -> bool:
    """Return whether the fuel trims contradict a no-fault acceptance: the ECU is compensating a fault.

    T-AUD-587: a long-term trim at or past +/-10 % (the CF-002/LC-001/RM-001 trim edge).
    T-AUD-1092: a total trim (STFT + LTFT) at or past +/-15 % (the C2 TRUE_RICH and lean edge, T-AUD-345). The short-term
    trim swings, so it counts only in the total; an absent half gives no total.
    T-AUD-1133: 2500 rpm and load trims reuse the same +/-10 % LTFT and +/-15 % total trim edges.
    """
    if obs.trims_blocked:
        return True
    pids = obs.obd_pids
    if any((v := pids.get(pid)) is not None and abs(v) >= 10.0 for pid in ("longft1", "longft2", "ltft_idle_pct", "ltft_2500_pct", "ltft_load_pct")):
        return True
    return any(
        (stft := pids.get(st)) is not None and (ltft := pids.get(lt)) is not None and abs(stft + ltft) >= 15.0
        for st, lt in (("shrtft1", "longft1"), ("shrtft2", "longft2"), ("stft_idle_pct", "ltft_idle_pct"), ("stft_2500_pct", "ltft_2500_pct"), ("stft_load_pct", "ltft_load_pct"))
    )


_HighIdleLimits = tuple[float | None, float | None, float | None, float | None]
_NO_HIGH_IDLE_LIMITS: _HighIdleLimits = (None, None, None, None)


def _nf001_high_idle_limits(rules: list[Rule]) -> _HighIdleLimits:
    """Return NF-001's ``(hc_max, co_max, lambda_low, lambda_high)`` from its ``obd_evidence`` rows (T-AUD-1263)."""
    # Match FaultFamily.NO_FAULT (only NF-001 in no_fault.json) to mirror _vpwr_gate / block_test_bad
    # and keep shim_conditions in no_fault.json aligned (test_t_aud_1116_shim_conditions_named.py).
    nf001 = next((r for r in rules if r.fault_family is FaultFamily.NO_FAULT), None)
    if nf001 is None:
        return _NO_HIGH_IDLE_LIMITS
    by_pid = {ev.pid: ev for ev in nf001.obd_evidence}
    hc_ev = by_pid.get("hc")
    co_ev = by_pid.get("co")
    lam_ev = by_pid.get("obd_lambda")
    return (
        hc_ev.value if hc_ev is not None else None,
        co_ev.value if co_ev is not None else None,
        lam_ev.range_low if lam_ev is not None else None,
        lam_ev.range_high if lam_ev is not None else None,
    )


def _high_idle_signs(
    obs: _Observation,
    high_idle_limits: _HighIdleLimits = _NO_HIGH_IDLE_LIMITS,
) -> tuple[str, ...]:
    """Return 2500 rpm gas signs outside NF-001's own limits; a missing value is no sign (T-AUD-1263)."""
    hc_max, co_max, lam_low, lam_high = high_idle_limits
    signs: list[str] = []
    hi_hc = obs.obd_pids.get("high_idle_hc")
    if hi_hc is not None and hc_max is not None and hi_hc > hc_max:
        signs.append(f"a 2500 rpm sample of HC {_count_text(hi_hc)} ppm")
    hi_co = obs.high_idle_co
    if hi_co is not None and co_max is not None and hi_co > co_max:
        signs.append(f"a 2500 rpm sample of CO {_count_text(hi_co)} %")
    hi_lam = obs.high_idle_lambda
    if hi_lam is not None and (
        (lam_low is not None and hi_lam < lam_low) or (lam_high is not None and hi_lam > lam_high)
    ):
        signs.append(f"a 2500 rpm lambda of {_count_text(hi_lam)}")
    return tuple(signs)


def _health_contradicted(
    obs: _Observation,
    high_idle_limits: _HighIdleLimits = _NO_HIGH_IDLE_LIMITS,
) -> bool:
    """A pending code, the MIL on, a stored, pending or permanent count above zero, a failed monitor (T-AUD-1129),
    low loaded supply (T-AUD-1127), C3/overheat gates (T-AUD-1132), or a bad 2500 rpm gas sample (T-AUD-1263)."""
    if obs.pending_dtcs or obs.active_mil is True:
        return True
    pids = obs.obd_pids
    counts = ("stored_dtc_count", "pending_dtc_count", "permanent_dtc_count")
    if any((n := pids.get(k)) is not None and n > 0 for k in counts):
        return True
    margin = pids.get("mode06_min_margin_pct")
    if margin is not None and margin < 0:
        return True
    loaded = pids.get("module_voltage_loaded_v")  # T-AUD-1127: below every running charging range (RESEARCH 413b OP06)
    if loaded is not None and loaded < _SUPPLY_LOW_V:
        return True
    if any(_c3_ef_gates(obs).values()):  # T-AUD-1132: app's own C3 electrical-reference gates
        return True
    ect = pids.get("ect_c")
    if ect is not None and ect > _OVERHEAT_DEFINITIVE_C:
        return True
    return bool(_high_idle_signs(obs, high_idle_limits))


def _count_text(n: float) -> str:
    """Format an integer count without a trailing ``.0`` (T-AUD-1259)."""
    return str(int(n)) if float(n).is_integer() else f"{n:g}"


def _open_signs(
    obs: _Observation,
    high_idle_limits: _HighIdleLimits = _NO_HIGH_IDLE_LIMITS,
) -> tuple[str, ...]:
    """T-AUD-1259: the open signs of ``_health_contradicted`` (T-AUD-1129, T-AUD-1263), in words, for the no-rule text."""
    signs: list[str] = []
    if obs.pending_dtcs:
        signs.append("pending code " + ", ".join(obs.pending_dtcs))
    if obs.active_mil is True:
        signs.append("the MIL on")
    pids = obs.obd_pids
    for key, word in (
        ("stored_dtc_count", "stored"),
        ("pending_dtc_count", "pending"),
        ("permanent_dtc_count", "permanent"),
    ):
        n = pids.get(key)
        if n is not None and n > 0:
            signs.append(f"{_count_text(n)} {word} code(s) counted")
    margin = pids.get("mode06_min_margin_pct")
    if margin is not None and margin < 0:
        signs.append(f"a failed monitor (Mode $06 margin {_count_text(margin)} %)")
    loaded = pids.get("module_voltage_loaded_v")
    if loaded is not None and loaded < _SUPPLY_LOW_V:
        signs.append(f"an ECU supply of {_count_text(loaded)} V under load (check battery and charging)")
    ef_signs = (
        ("dlc_signal_ground_drop_v", "a ground drop of {v} V at the diagnostic socket"),
        ("koeo_map_baro_delta_kpa", "a KOEO MAP/baro difference of {v} kPa"),
        ("module_voltage_loaded_v", "a failed fuel response at {v} V loaded supply"),
    )
    # T-AUD-1132: zip values in _c3_ef_gates order (EF-001, EF-002, EF-003) without repeating rule IDs in _open_signs
    for is_open, (key, template) in zip(_c3_ef_gates(obs).values(), ef_signs, strict=True):
        val = pids.get(key)
        if is_open and val is not None:
            signs.append(template.format(v=_count_text(val)))
    ect = pids.get("ect_c")
    if ect is not None and ect > _OVERHEAT_DEFINITIVE_C:
        signs.append(f"a coolant temperature of {_count_text(ect)} C")
    signs.extend(_high_idle_signs(obs, high_idle_limits))
    return tuple(signs)


def _reads_healthy(
    obs: _Observation,
    high_idle_limits: _HighIdleLimits = _NO_HIGH_IDLE_LIMITS,
) -> bool:
    """T-AUD-1094: healthy gas with no stored code, no MIL and no compensating trim; anything less is unknown."""
    return (
        obs.chemistry_state is ChemistryState.NORMAL_OPERATION
        and not (obs.dtcs or obs.pending_dtcs or obs.permanent_dtcs or obs.active_mil)
        and not _trims_contradict_health(obs)
        and not _health_contradicted(obs, high_idle_limits)
    )


def _has_signal_evidence(rule: Rule, obs: _Observation) -> bool:
    """T-AUD-1137: True when any chemistry or OBD row of ``rule`` is satisfied (a code alone is not enough)."""
    return any(_check_chemistry_evidence(ev, obs) for ev in rule.chemistry_evidence) or any(
        not ev.absent_ok and _check_obd_evidence(ev, obs) for ev in rule.obd_evidence
    )


def _score_rule(rule: Rule, obs: _Observation) -> float | None:
    """Return the clamped score for a firing rule, applying C2/C3/C4/C5/C6 overrides if present."""
    if rule.rule_id == "NF-001" and (
        _trims_contradict_health(obs) or _health_contradicted(obs, _nf001_high_idle_limits([rule]))
    ):
        return None
    # T-AUD-1137 / T-AUD-1282: a stored code alone names no located fault without chemistry or OBD signal evidence
    if (
        rule.rule_id in _CODE_ALONE_NOT_ENOUGH
        and any(_check_dtc_evidence(ev, obs) for ev in rule.dtc_evidence)
        and not _has_signal_evidence(rule, obs)
    ):
        return None
    # T-AUD-1085: a high trim is only the ECU's belief; rich measured gas rules out a lean-gas fault
    if rule.rule_id in _LEAN_GAS_RULES and _rich_side(obs):
        return None
    if rule.rule_id == "MF-001" and not _has_own_strong_evidence(rule, obs) and not _misfire_gas(rule, obs):
        return None
    # T-AUD-1100: the mirror case, a negative trim or P0172 against lean measured gas is a false-rich reading
    if rule.rule_id in _RICH_GAS_RULES and _lean_side(obs):
        return None
    # T-AUD-1101: rich gas while the ECU reads lean is a false-lean fault (EF-001, SF-002, EL-001); RM-002 still names the gas
    if rule.rule_id == "RM-001" and _rich_side(obs) and _ecu_reads_lean(obs):
        return None
    if (
        rule.rule_id in _OWN_ROW_RULES
        and not _has_own_strong_evidence(rule, obs)
        and not (rule.rule_id == "MW-001" and _hc_climbs(obs))
    ):
        return None
    # T-AUD-1105: a stored cam-timing code names the cause of the same gas (CT-007), so the ring-wear rule steps back
    if rule.rule_id == "MW-001" and DTCRoutingTag.VVT_HISTORY in obs.dtc_routing_tags:
        return None
    # T-AUD-1113: gas that names a cam fault itself goes to its own rule (CT-001, 009, 010, 011); CT-007 knows no direction
    if rule.rule_id == "CT-007" and obs.chemistry_state in _CAM_GAS_STATES:
        return None
    c9_state = _health_confirmation_state(obs)
    c3_state = _control_plausibility_state(obs)
    c6_state = _sensor_dynamics_state(obs)
    c6_decisive = c6_state in {
        SensorDynamicsState.O2_LAZY_OR_BIASED,
        SensorDynamicsState.MAF_UNDERREAD,
    }
    c5_state = _lean_root_cause_state(obs)
    c5_decisive = c5_state in {
        LeanRootCauseState.VACUUM_LEAK_TRIM_PATTERN,
        LeanRootCauseState.FUEL_DELIVERY_SHORTFALL,
        LeanRootCauseState.MAF_UNDERREAD,
    }
    c4_state = _c4_signal_state(obs)
    c4_decisive = c4_state in {
        C4SignalState.LEAK,
        C4SignalState.PERSIST_BIAS,
        C4SignalState.PERSIST_LEAN,
    }

    if c3_state == ControlPlausibilityState.CONTROL_REFERENCE_FAULT:
        if _c3_ef_gates(obs).get(rule.rule_id, False):
            return _override_boost(rule, obs)
        # C3 precedence prunes sensor faults unless decisive sensor dynamic evidence exists
        if rule.rule_id in ["SF-001", "SF-002"] and not c6_decisive:
            return None
        # T-AUD-583: a C3 reference fault outranks misfire/catalyst on SUGGESTIVE gas alone (T-AUD-568 guard widened)
        if rule.rule_id in ["MF-001", "CF-001"] and not _has_own_strong_evidence(rule, obs):
            return None
        # C3 precedence also prunes C4 leak and lean rules
        if rule.rule_id in ["EL-001", "EL-003", "LC-001", "LC-002"]:
            return None

    # T-AUD-1085: C5 names the cause of a lean mixture, so it decides nothing on rich measured gas
    c5_active_decisive = (
        c5_decisive and c3_state != ControlPlausibilityState.CONTROL_REFERENCE_FAULT and not _rich_side(obs)
    )
    c4_active_decisive = c4_decisive and c3_state != ControlPlausibilityState.CONTROL_REFERENCE_FAULT

    if c5_active_decisive and c4_active_decisive:
        if c4_state == C4SignalState.LEAK:
            # C4 LEAK (direct gas/oxygen detection) wins over C5 indirect trim pattern
            c5_active_decisive = False
        elif c4_state == C4SignalState.PERSIST_BIAS:
            # C5 (better-grounded lean) wins over C4 (anecdotal bias check)
            c4_active_decisive = False
        # Else (PERSIST_LEAN): concordant, both stay True

    if c5_active_decisive:
        # C5 is decisive. If C4 is discordant (LEAK or PERSIST_BIAS), C5 (better grounded) wins, suppressing C4.
        if (
            rule.rule_id in ["LC-001", "LC-002", "LC-003", "VL-001", "VL-002", "VL-003"]
            and all(_check_obd_evidence(e, obs) for e in rule.obd_evidence if e.tier == EvidenceTier.GATING)
        ):
            return _override_boost(rule, obs)
        # Suppress discordant C4 boosts (LEAK and PERSIST_BIAS rules) under C5 precedence
        if rule.rule_id in ["EL-001", "EL-003", "SF-001", "SF-002", "SF-008"]:
            return None

    elif c4_active_decisive:
        # C5 is NOT decisive, but C4 is decisive.
        if c4_state == C4SignalState.LEAK:
            if rule.rule_id in ["EL-001", "EL-003"]:
                return _override_boost(rule, obs)
            if rule.rule_id in ["LC-001", "LC-002", "SF-001", "SF-002", "SF-008"]:
                return None
        elif c4_state == C4SignalState.PERSIST_LEAN:
            if rule.rule_id in ["LC-001", "LC-002"]:
                return _override_boost(rule, obs)
            if rule.rule_id in ["EL-001", "EL-003", "SF-001", "SF-002", "SF-008"]:
                return None
        elif c4_state == C4SignalState.PERSIST_BIAS:
            if rule.rule_id in ["SF-001", "SF-002", "SF-008"]:
                return _override_boost(rule, obs)
            if rule.rule_id in ["EL-001", "EL-003", "LC-001", "LC-002"]:
                return None

    # Fall back to C6 sensor dynamics if neither C5 nor C4 is decisive
    if not c5_active_decisive and not c4_active_decisive:
        if c6_decisive:
            # T-AUD-568: under decisive C6, misfire/catalyst need their own DEFINITIVE or DTC row (MF-001 "with P0300-P0312 DTC confirmation")
            if rule.rule_id in ["MF-001", "CF-001"] and not _has_own_strong_evidence(rule, obs):
                return None
            if rule.rule_id in ["SF-005", "SF-008", "SF-001", "SF-002"]:
                return _override_boost(rule, obs)
            if rule.rule_id in ["NF-001"]:
                return None


    c2_stft_idle = obs.obd_pids.get("stft_idle_pct")
    c2_ltft_idle = obs.obd_pids.get("ltft_idle_pct")
    c2_index = obs.obd_pids.get("catalyst_index_ratio")
    c2_trims_known = c2_stft_idle is not None and c2_ltft_idle is not None
    c2_index_known = c2_index is not None
    c2_cat_fail = c2_index_known and c2_index > 0.75  # S037 Ford bank monitor: index ratio <= 0.75 passes (T-AUD-328)

    if c9_state == HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED:
        if rule.rule_id in ["NF-001"]:
            c3_active = c3_state == ControlPlausibilityState.CONTROL_REFERENCE_FAULT
            # T-AUD-672 D3: decisive C5 and a failing C2 catalyst index are fault evidence too.
            if c3_active or c6_decisive or c4_decisive or c5_decisive or c2_cat_fail:
                return None
            # T-AUD-1130: C9 confirms health only on gas that passes the rule's own gates (never on base_weight)
            if _score_rule_raw(rule, obs) is None:
                return None
            return _override_boost(rule, obs)

    # T-AUD-672 D2: an absent column stays absent (never 0.0); each family is judged only on the columns it needs.
    if c2_trims_known or c2_index_known:
        is_rich = c2_trims_known and c2_stft_idle + c2_ltft_idle <= -15.0  # S029/S030: between -10 % per trim and -20 % total; mirrors the +15 % lean edge (T-AUD-345)
        is_cat_fail = c2_cat_fail

        if is_rich:
            c2_state = "TRUE_RICH"
        elif is_cat_fail:
            c2_state = "LOW_OSC_OR_HIGH_INDEX"
        else:
            c2_state = "NORMAL"

        if rule.rule_id in ["RM-001", "RM-003", "RM-004"] and c2_trims_known:
            if c2_state == "TRUE_RICH":
                return _override_boost(rule, obs)
            return None
        if rule.rule_id in ["CF-001", "CF-006", "CF-007"]:  # T-AUD-587: CF-002 (masking) needs a working catalyst
            if c2_state == "LOW_OSC_OR_HIGH_INDEX":
                return _override_boost(rule, obs)
            if c2_state == "TRUE_RICH" or c2_index_known:
                return None

    # T-AUD-1091: low CO2 alone is no catalyst evidence (rich, lean and misfire gas lower it too)
    # T-AUD-1112: NOx is none on lean gas either; a three-way catalyst cannot reduce NOx there
    # T-AUD-1114, T-AUD-1143: nor with a stored P0401; the code names the EGR flow fault (LC-006)
    if (
        rule.rule_id == "CF-001"
        and not _has_own_strong_evidence(rule, obs)
        and (
            _lean_side(obs)
            or "P0401" in obs.dtcs
            or not any(e.pid == "nox" and _check_obd_evidence(e, obs) for e in rule.obd_evidence)
        )
    ):
        return None

    return _score_rule_raw(rule, obs)


def _speaks_alone(rule: Rule, obs: _Observation) -> bool:
    """The rulings under which one SUGGESTIVE row is enough (T-AUD-1096)."""
    if rule.rule_id == "MF-001":  # T-AUD-1095: gross HC
        return _gross_misfire_hc(obs)
    if rule.rule_id == "CF-001":  # T-AUD-1091: NOx past a catalyst
        return any(e.pid == "nox" and _check_obd_evidence(e, obs) for e in rule.obd_evidence)
    # rich gas is the second fact: false lean (T-AUD-1085) or a rich mixture (RM-002: T-AUD-1103)
    if rule.rule_id in ("EL-001", "RM-001", "RM-002"):
        return _rich_side(obs)
    if rule.rule_id == "LC-001":  # T-AUD-1098: lean gas and a positive trim agree
        return _lean_side(obs)
    return False


def _zero_trims_alone(rule: Rule, obs: _Observation) -> bool:
    """T-AUD-1099: True when EF-003 (trims frozen) has only its two GATING trim rows.

    Trims near 0 % are also what a healthy or barely compensating car reads, so they open the rule and prove nothing;
    it needs its code or a lambda gap. Other gates stay evidence: a stuck O2 voltage (SF-003, SF-009) is abnormal.
    """
    return rule.rule_id == "EF-003" and not _has_own_strong_evidence(rule, obs)


# T-AUD-1103: gas states whose bands fit several fault families, so the state names no fault by itself. A state of one
# family (GDI_HPFP_INTERNAL_SEAL_LEAK, CATALYST_OVERWHELMED) does name it.
_SHARED_GAS_STATES = frozenset({ChemistryState.TIMING_RETARDED, ChemistryState.POA_SIGNATURE})


def _lone_weak_row(rule: Rule, obs: _Observation) -> bool:
    """T-AUD-1096: True when one SUGGESTIVE row is all the evidence the rule has.

    Such a row names no fault: low CO2, high HC or a negative trim each fits several faults, and so does a chemistry
    state in ``_SHARED_GAS_STATES``. Any other satisfied chemistry row, a positive DTC row (a pending code counts,
    T-AUD-577), a GATING or DEFINITIVE row, or a second row is more than that.
    """
    chem = [e for e in rule.chemistry_evidence if _check_chemistry_evidence(e, obs)]
    if _has_own_strong_evidence(rule, obs) or any(e.state not in _SHARED_GAS_STATES for e in chem):
        return False
    met = [e.tier for e in chem]
    met += [e.tier for e in rule.obd_evidence if not e.absent_ok and _check_obd_evidence(e, obs)]
    return met == [EvidenceTier.SUGGESTIVE] and not _speaks_alone(rule, obs)


def _strict_support(rule: Rule, obs: _Observation) -> bool:
    """F-C1-1 (T-COMA-6): on NORMAL_OPERATION or FLAT_CAMSHAFT chemistry, does the rule have enough support to fire?

    On any other chemistry state only a lone weak row or zero trims alone are too little (T-AUD-1096, T-AUD-1099).
    True for a rule whose rows are all GATING.
    Otherwise the rule needs one of: a satisfied DEFINITIVE row, a satisfied positive DTC row (any_match or
    all_match), two satisfied non-GATING rows, or a satisfied GATING chemistry row plus one satisfied non-GATING
    row. A satisfied ``none_present`` or ``only_codes`` DTC row is an exclusion and a NORMAL_OPERATION chemistry row is the healthy
    reading itself, so neither is support. A rule with no ``chemistry_evidence`` rows makes no gas claim, so healthy
    gas is not evidence against it and a satisfied non-chemistry GATING row plus one satisfied non-GATING row is also
    enough support.
    """
    if obs.chemistry_state not in (ChemistryState.NORMAL_OPERATION, ChemistryState.FLAT_CAMSHAFT):  # T-AUD-590: FLAT_CAMSHAFT gas is the healthy window
        return not (_lone_weak_row(rule, obs) or _zero_trims_alone(rule, obs))
    # T-AUD-1110: P0606 (EF-004's GATING row) is the ECU reporting its own internal fault; healthy gas does not contradict it
    if rule.rule_id == "EF-004":
        return True
    normal = ChemistryState.NORMAL_OPERATION  # the healthy reading is a row, never evidence of a fault
    rows = [(e.tier, e.state is not normal and _check_chemistry_evidence(e, obs), None) for e in rule.chemistry_evidence]
    rows += [(e.tier, _check_obd_evidence(e, obs), None) for e in rule.obd_evidence]
    rows += [(e.tier, _check_dtc_evidence(e, obs), e.strategy) for e in rule.dtc_evidence]
    support = [r for r in rows if r[0] != EvidenceTier.GATING]
    if not support:
        return True
    sat = [r for r in support if r[1] and r[2] not in ("none_present", "only_codes")]
    if any(t == EvidenceTier.DEFINITIVE or st in ("any_match", "all_match") for t, _s, st in sat):
        return True
    chem_gate = any(
        e.tier == EvidenceTier.GATING and e.state is not normal and _check_chemistry_evidence(e, obs)
        for e in rule.chemistry_evidence
    )
    # T-AUD-1020: a rule with no gas claim whose own (non-chemistry) GATING row is met
    obd_gate = not rule.chemistry_evidence and any(
        t == EvidenceTier.GATING and s and st not in ("none_present", "only_codes") for t, s, st in rows
    )
    return len(sat) >= 2 or ((chem_gate or obd_gate) and len(sat) >= 1)


def _score_rule_raw(rule: Rule, obs: _Observation) -> float | None:
    """Return the clamped score for a firing rule, or ``None`` if the rule
    does not fire.

    Firing predicate (per algorithm step 1, clarified):
      (a) every GATING evidence row is satisfied, AND
      (b) at least one evidence row of any tier is satisfied (a none_present or only_codes DTC row does not count, T-AUD-108).

    Score = base_weight
          + 0.10 per satisfied non-GATING DEFINITIVE
          + 0.05 per satisfied non-GATING SUGGESTIVE,
    clamped at ``min(confidence_ceiling, 1.0)`` (or just 1.0 if
    ``confidence_ceiling`` is None). GATING evidence is counted only as a
    precondition, not toward the score.
    """
    if not _gating_passes(rule, obs):
        return None

    score = rule.base_weight
    any_satisfied = False

    for ev in rule.chemistry_evidence:
        satisfied = _check_chemistry_evidence(ev, obs)
        if satisfied:
            any_satisfied = True
            if ev.tier == EvidenceTier.DEFINITIVE:
                score += _TIER_BONUS_DEFINITIVE
            elif ev.tier == EvidenceTier.SUGGESTIVE:
                score += _TIER_BONUS_SUGGESTIVE
            # GATING: no score bonus, but already counted as "any satisfied"

    for obd_ev in rule.obd_evidence:
        satisfied = _check_obd_evidence(obd_ev, obs)
        if satisfied:
            any_satisfied = any_satisfied or not obd_ev.absent_ok  # T-AUD-923: an absent_ok row is an exclusion
            if obd_ev.tier == EvidenceTier.DEFINITIVE:
                score += _TIER_BONUS_DEFINITIVE
            elif obd_ev.tier == EvidenceTier.SUGGESTIVE:
                score += _TIER_BONUS_SUGGESTIVE

    for dtc_ev in rule.dtc_evidence:
        satisfied = _check_dtc_evidence(dtc_ev, obs)
        if satisfied:
            # An absent code is not evidence for the fault: a satisfied none_present row gates and scores, but
            # does not by itself make the rule fire (T-AUD-108; MW-006 fired on an empty payload).
            any_satisfied = any_satisfied or dtc_ev.strategy not in ("none_present", "only_codes")
            if dtc_ev.tier == EvidenceTier.DEFINITIVE:
                score += _TIER_BONUS_DEFINITIVE
            elif dtc_ev.tier == EvidenceTier.SUGGESTIVE:
                score += _TIER_BONUS_SUGGESTIVE

    if not any_satisfied:
        # Firing predicate (b): need ≥1 satisfied row of any tier.
        # Spec clarification — see module docstring.
        return None
    if not _strict_support(rule, obs):
        return None

    ceiling = rule.confidence_ceiling if rule.confidence_ceiling is not None else _CONFIDENCE_HARD_CAP
    return min(score, ceiling)


def _prune_attribution(rule: Rule, obs: _Observation) -> tuple[str, str] | None:
    """Attribute *why* a rule did not fire — telemetry only (FT-3).

    Returns ``None`` when the rule fires on its own rows (``_score_rule_raw`` would
    return a score), or ``(prune_reason, failed_gating_key)`` when it is pruned. The
    predicate below is the exact complement of ``_score_rule_raw``'s firing test. A
    C2-C9 override in ``_score_rule`` can still suppress a rule this returns None for;
    the caller attributes that as ``override`` (T-AUD-111):

      - A GATING chemistry row fails  → ("chemistry", "gas_lab_state")
      - A GATING OBD row fails        → ("missing_evidence", "obd:<pid>")
      - A GATING DTC row fails        → ("missing_evidence", "dtc:<strategy>")
        (first unsatisfied GATING row wins, evaluated chemistry→OBD→DTC, the
         same order as ``_gating_passes``)
      - GATING passes but no evidence row of any tier is satisfied (a none_present or only_codes DTC row does not count)
                                      → ("missing_evidence", "no_evidence_satisfied")

    This recomputes the evidence checks rather than threading state out of
    ``_score_rule`` — keeping the scoring path byte-identical (FT-3 criterion 1).
    """
    # GATING-tier failures, in the same order _gating_passes evaluates them.
    for ev in rule.chemistry_evidence:
        if ev.tier == EvidenceTier.GATING and not _check_chemistry_evidence(ev, obs):
            return (_PRUNE_REASON_CHEMISTRY, _GATING_KEY_CHEMISTRY)
    for obd_ev in rule.obd_evidence:
        if obd_ev.tier == EvidenceTier.GATING and not _check_obd_evidence(obd_ev, obs):
            return (_PRUNE_REASON_MISSING_EVIDENCE, f"obd:{obd_ev.pid}")
    for dtc_ev in rule.dtc_evidence:
        if dtc_ev.tier == EvidenceTier.GATING and not _check_dtc_evidence(dtc_ev, obs):
            return (_PRUNE_REASON_MISSING_EVIDENCE, f"dtc:{dtc_ev.strategy}")

    # GATING passed — check firing-predicate (b): ≥1 satisfied row of any tier.
    any_satisfied = (
        any(_check_chemistry_evidence(ev, obs) for ev in rule.chemistry_evidence)
        or any(not ev.absent_ok and _check_obd_evidence(ev, obs) for ev in rule.obd_evidence)  # T-AUD-923
        or any(
            ev.strategy not in ("none_present", "only_codes") and _check_dtc_evidence(ev, obs)
            for ev in rule.dtc_evidence
        )  # T-AUD-108
    )
    if not any_satisfied:
        return (_PRUNE_REASON_MISSING_EVIDENCE, _GATING_KEY_NO_EVIDENCE)
    if not _strict_support(rule, obs):
        return (_PRUNE_REASON_MISSING_EVIDENCE, _GATING_KEY_WEAK_SUPPORT)

    return None  # rule fires — not pruned


# =============================================================================
# Competition resolver
# =============================================================================


def _tiebreak_key(item: tuple[Rule, float]) -> tuple[float, float, str]:
    """Sort key for descending-best ordering within a competition group AND
    across groups. Highest first via negation of float keys.

    Per spec step 4-5: highest clamped score wins; ties → highest base_weight;
    ties → lexicographically smallest rule_id (deterministic).
    """
    rule, score = item
    return (-score, -rule.base_weight, rule.rule_id)


def _observation_implied_families(obs: _Observation) -> frozenset[FaultFamily]:
    """Return fault families corroborated by already-observed chemistry/DTC tags."""
    families: set[FaultFamily] = set()
    if obs.chemistry_state is not None:
        families.update(_CHEMISTRY_FAMILY_HINTS.get(obs.chemistry_state, frozenset()))
    for tag in obs.dtc_routing_tags:
        families.update(_DTC_ROUTING_TAG_FAMILY_HINTS.get(tag, frozenset()))
    return frozenset(families)


def _corroboration_count(rule: Rule, obs: _Observation) -> int:
    """Count independent chemistry/tag signals that imply ``rule.fault_family``."""
    count = 0
    if (
        obs.chemistry_state is not None
        and rule.fault_family
        in _CHEMISTRY_FAMILY_HINTS.get(obs.chemistry_state, frozenset())
    ):
        count += 1
    for tag in obs.dtc_routing_tags:
        if rule.fault_family in _DTC_ROUTING_TAG_FAMILY_HINTS.get(tag, frozenset()):
            count += 1
    return count


def _is_evidence_corroborated(rule: Rule, obs: _Observation) -> bool:
    """True when the case's own evidence implies the candidate rule family."""
    return rule.fault_family in _observation_implied_families(obs)


def _has_stored_code(rule: Rule, obs: _Observation) -> bool:
    """True when a positive DTC row of the rule is met by a stored code."""
    return any(e.strategy in ("any_match", "all_match") and _check_dtc_evidence(e, obs) for e in rule.dtc_evidence)


def _rank_with_evidence_tiebreak(
    candidates: list[tuple[Rule, float]],
    obs: _Observation,
) -> list[tuple[Rule, float]]:
    """Sort candidates, then promote corroborated families inside the FT-1 band."""
    ranked = sorted(candidates, key=_tiebreak_key)
    if not ranked:
        return []

    top_rule, top_score = ranked[0]
    if _is_evidence_corroborated(top_rule, obs):
        return ranked

    in_band = [
        item
        for item in ranked
        if top_score - item[1] <= _EVIDENCE_TIEBREAK_SCORE_BAND + _FLOAT_EPSILON
    ]
    corroborated = []
    for item in in_band:
        rule, score = item
        score_gap = top_score - score
        has_exact_score = score_gap <= _FLOAT_EPSILON
        # T-AUD-1106: the gas state alone does not lift a rule over an equal one that has its own stored code
        if _has_stored_code(top_rule, obs) and not _has_stored_code(rule, obs):
            has_exact_score = False
        has_multi_signal_gap = _corroboration_count(rule, obs) >= 2
        if _is_evidence_corroborated(rule, obs) and (
            has_exact_score or has_multi_signal_gap
        ):
            corroborated.append(item)
    if not corroborated:
        return ranked

    promoted = sorted(corroborated, key=_tiebreak_key)[0]
    return [promoted, *(item for item in ranked if item != promoted)]


def _apply_competition(
    scored: list[tuple[Rule, float]],
    obs: _Observation,
) -> tuple[Rule, float] | None:
    """Resolve firing rules per spec steps 4-5.

    Step 4: within each ``competition_group``, the highest-scoring rule wins
    (with tiebreakers). Step 5: across group winners, the highest-scoring wins
    (same tiebreakers). Returns ``(rule, clamped_score)`` or ``None`` if nothing
    fired.
    """
    if not scored:
        return None

    groups: dict[str, list[tuple[Rule, float]]] = {}
    for rule, score in scored:
        groups.setdefault(rule.competition_group, []).append((rule, score))

    group_winners: list[tuple[Rule, float]] = []
    for group_members in groups.values():
        group_winners.append(_rank_with_evidence_tiebreak(group_members, obs)[0])

    return _rank_with_evidence_tiebreak(group_winners, obs)[0]


# =============================================================================
# Output translator
# =============================================================================


def _hardware_gate(rule: Rule, payload: dict[str, Any]) -> bool:
    """True when a GDI-only rule cannot apply (T-COMA-18, F-C1-6; wiki 04 RULE_HORIZON_PRUNE "MODERN only | GDI").

    The rule stays when the VIN decode says GDI, when the resolved era is MODERN, or when no era is sent (a
    direct router call). The fuel type only ever keeps the rule (GDI); a decoded PORT_INJECTION never prunes it,
    because it is also the decoder's default when the fuel system is unknown. Only the era prunes.
    """
    if rule.precondition != _GDI_PRECONDITION:
        return False
    if str((payload.get("metadata") or {}).get("fuel_delivery_type") or "") == "GDI":
        return False
    horizon = payload.get("horizon_ctx")
    return horizon is not None and str(horizon) != "HORIZON_MODERN"


def _catalyst_gate(rule: Rule, payload: dict[str, Any]) -> bool:
    """T-AUD-1093: True when a catalyst fault cannot apply because the car has no catalyst.

    Only a sent ``False`` (de-cat, or a VIN decode without a catalyst) prunes; an absent value is unknown and keeps
    the rule.
    """
    if rule.fault_family is not FaultFamily.CATALYST_FAILURE:
        return False
    return (payload.get("metadata") or {}).get("has_catalyst") is False


def _vpwr_gate(rule: Rule, payload: dict[str, Any]) -> bool:
    """True when a sensor-fault or no-fault rule must be suppressed on an out-of-band rail.

    T-COMV2-VPWR-GATE-1: suppress sensor-fault routing on bad rail
    (wiki 08_scoring_to_fusion_rework.md:101, 02_lab_input_contract.md:142).
    Reads ``perception_result.qualifiers`` via ``getattr`` or ``dict.get`` to
    keep the shim's COMLab import firewall.
    """
    if rule.fault_family not in (FaultFamily.SENSOR_FAULT, FaultFamily.NO_FAULT):  # T-AUD-1127: no health on a bad rail
        return False
    return _rail_out_of_band(payload)


def _rail_out_of_band(payload: dict[str, Any]) -> bool:
    """True when COMLab's perception qualifiers carry RAIL_OUT_OF_BAND (T-AUD-1127: split out of ``_vpwr_gate``)."""
    pr = payload.get("perception_result")
    if pr is None:
        return False
    if hasattr(pr, "qualifiers"):
        qualifiers = getattr(pr, "qualifiers")
    elif isinstance(pr, dict):
        qualifiers = pr.get("qualifiers")
    else:
        return False
    if not qualifiers or isinstance(qualifiers, (str, bytes)):
        return False
    try:
        return _QUALIFIER_RAIL_OUT_OF_BAND in qualifiers
    except TypeError:
        return False


def _block_test_positive(payload: dict[str, Any]) -> bool:
    """True when gas_lab_output.block_test_passed is literally True (T-AUD-1281: mirrors ``_rail_out_of_band``)."""
    gas = payload.get("gas_lab_output")
    if gas is None:
        return False
    if hasattr(gas, "block_test_passed"):
        val = getattr(gas, "block_test_passed")
    elif isinstance(gas, dict):
        val = gas.get("block_test_passed")
    else:
        return False
    return val is True


def _non_starter_gate(payload: dict[str, Any]) -> bool:
    """True when the routing directive marks a will_not_start session (wiki 07 RULE_LAB_SUPPRESSION).

    ``route_symptom`` sets ``suppress_gaslab`` exactly when ``engine_state ==
    "will_not_start"``. Read with ``getattr`` so the shim keeps its COMLab
    import firewall; an absent directive is no gate. T-AUD-828: a dict
    directive is read with ``.get``, as ``_perception_guarded`` does.
    """
    directive = payload.get("routing_directive")
    if isinstance(directive, dict):
        return bool(directive.get("suppress_gaslab", False))
    return bool(getattr(directive, "suppress_gaslab", False))


def _translate_to_output(
    winner: tuple[Rule, float] | None,
    payload: dict[str, Any],
    non_starter_gate: bool = False,
    reads_healthy: bool = False,
    stored_codes: tuple[str, ...] = (),
    open_signs: tuple[str, ...] = (),
) -> dict[str, Any]:
    """Build a v1-shaped ``OrchestratorFinalUIOutput`` dict.

    On no-fire, matches v1's no-fault sentinel (``fault_atlas_router.py``
    L806-836): ``fault_code = "OPTIMAL_HEALTH"``, ``fault_family = "no_fault"``,
    ``severity_level = "OPTIMAL_HEALTH"``. Without ``reads_healthy`` the severity is
    ``NOT_ASSESSED``, the text claims no health (T-AUD-1094) and names ``stored_codes`` (T-AUD-1109). On no-fire under the non_starter
    family gate (T-COMA-1), returns the ``NS-NO-RULE`` verdict instead, which
    COMLab marks abstained with reason ``no_rule``. Returns a plain dict; reconstruction
    into the Pydantic ``OrchestratorFinalUIOutput`` happens at the COMLab
    boundary (in ``fault_atlas_router.py``) — that keeps the COMLab import
    firewall intact on the shim side.
    """
    # session_id + user_input_echo_audit are stricter on the OUTPUT schema than
    # the inbound payload guarantees (UUID4-required, non-null-required). The
    # payload_mirrors helpers default them per the COMLab contract WITHOUT
    # importing COMLab — see REG-V2-INTEGRATE-SCHEMA-DRIFT. A missing/invalid
    # session_id yields a STABLE sentinel (never a fresh per-call UUID) so the
    # v1/v2 side-by-side harness can still line cases up by id.
    session_id = resolve_session_id(payload)
    metadata = payload.get("metadata") or {}
    vin_confidence = metadata.get("vin_confidence", "NONE")
    horizon_ctx = payload.get("horizon_ctx", "HORIZON_LEGACY")
    degradation_mode = payload.get("degradation_mode", "FULL_FUSION")

    routing_directive_echo = {
        "suppress_gaslab": False,
        "suppress_obd_live_pids": False,
        "suppress_mode06_ui": False,
        "cold_start_mode": False,
        "reasons": [],
    }

    if winner is None and non_starter_gate:
        verdict = {
            "is_fault_detected": True,
            "fault_code": NON_STARTER_NO_RULE_CODE,
            "fault_name": _NON_STARTER_NO_RULE_NAME,
            "fault_family": FaultFamily.NON_STARTER.value,
            "display_headline": _NON_STARTER_NO_RULE_NAME,
            "confidence_score": 0.0,
            "actionable_remediation": _NON_STARTER_NO_RULE_REMEDIATION,
            "differential_siblings": [],
        }
        severity = "WARNING_DEGRADED_PERFORMANCE"
        confidence_rating = "DEGRADED_ASSURANCE"
        verdict_aliases = {
            "fault_id": NON_STARTER_NO_RULE_CODE,
            "ui_diagnostic_string": _NON_STARTER_NO_RULE_NAME,
            "confidence": 0.0,
        }
        mechanical_failure_mode = _NON_STARTER_NO_RULE_NAME
        ui_remediation_steps = [_NON_STARTER_NO_RULE_REMEDIATION]
    elif winner is None:
        unknown_name, unknown_remediation = _unknown_text(stored_codes, open_signs)
        headline = _NO_FAULT_HEADLINE if reads_healthy else _fit_text(unknown_name, _HEADLINE_MAX)  # T-AUD-1262
        verdict = {
            "is_fault_detected": False,
            "fault_code": _NO_FAULT_FAULT_CODE,
            "fault_name": _NO_FAULT_FAULT_NAME if reads_healthy else unknown_name,
            "fault_family": _NO_FAULT_FAMILY,
            "display_headline": headline,
            "confidence_score": 0.0,
            "actionable_remediation": _NO_FAULT_REMEDIATION if reads_healthy else unknown_remediation,
            "differential_siblings": [],
        }
        severity = _NO_FAULT_SEVERITY if reads_healthy else _UNKNOWN_SEVERITY
        confidence_rating = "LOW_CERTAINTY"
        # Backward-compat alias keys the test suite reads against.
        # ``fault_id`` mirrors ``fault_code``; ``ui_diagnostic_string`` mirrors
        # ``display_headline``; ``confidence`` mirrors ``confidence_score``.
        verdict_aliases = {
            "fault_id": _NO_FAULT_FAULT_CODE,
            "ui_diagnostic_string": headline,
            "confidence": 0.0,
        }
        mechanical_failure_mode = (
            "No fault detected — all diagnostics within specification"
            if reads_healthy
            else _fit_text(unknown_name, _FAILURE_MODE_MAX)
        )
        ui_remediation_steps = ["Continue routine maintenance"] if reads_healthy else []
    else:
        rule, clamped_score = winner
        # F-C1-3 (T-COMA-5): a no-fault rule (NF-001/NF-002) that wins is a healthy verdict, not a fault
        no_fault_winner = rule.fault_family == FaultFamily.NO_FAULT
        shown_name = rule.display_name or rule.description  # T-AUD-1253: the mechanic-facing name, else the description
        verdict = {
            "is_fault_detected": not no_fault_winner,
            "fault_code": rule.rule_id,
            "fault_name": shown_name,
            "fault_family": rule.fault_family.value,
            "display_headline": shown_name[:140],  # wiki: v1 L843 (140-char ceiling)
            "confidence_score": clamped_score,
            "actionable_remediation": "See diagnostic verdict for next steps.",
            "differential_siblings": [],
        }
        # T-AUD-94: HIGH_ASSURANCE at >= 0.80 (wiki CW0375, = ABSTAIN_FLOOR); v1 MIN_CONFIDENCE_THRESHOLD 0.70 is a v1 routing floor
        severity = _NO_FAULT_SEVERITY if no_fault_winner else "WARNING_DEGRADED_PERFORMANCE"
        confidence_rating = "HIGH_ASSURANCE" if clamped_score >= 0.80 else "DEGRADED_ASSURANCE"  # wiki: 09 CW0375 (T-AUD-94), = ABSTAIN_FLOOR
        verdict_aliases = {
            "fault_id": rule.rule_id,
            "ui_diagnostic_string": shown_name[:140],
            "confidence": clamped_score,
        }
        mechanical_failure_mode = rule.description[:280]  # wiki: v1 mechanical_failure_mode 280-char cap; the engineering note (T-AUD-1253)
        ui_remediation_steps = []

    return {
        "session_id": session_id,
        "execution_meta": {
            "resolved_horizon": horizon_ctx,
            "degradation_mode": degradation_mode,
            "processing_confidence_rating": confidence_rating,
            "vin_confidence": vin_confidence,
            "lab_routing_directive": routing_directive_echo,
        },
        "diagnostic_verdict": verdict,
        "performance_analytics": {
            "kinetic_power_loss_pct": None,
            "catalyst_efficiency_index_pct": None,
            "lambda_perception_delta": 0.0,
            "o2_sensor_bias_verdict": None,
            "severity_level": severity,
        },
        "fault_enrichment": {
            "component_group": None,
            "impacted_subsystems": [],
            "mechanical_failure_mode": mechanical_failure_mode,
            "ui_remediation_steps": ui_remediation_steps,
            "editor_severity_hint": None,
        },
        # Passes the inbound echo through verbatim, or emits the schema sentinel
        # (submitted_at=<now>, groups=[]) when absent — per UserInputEchoAudit
        # docstring. Consumer: PRD §5.5 — Screen 6 echo audit.
        "user_input_echo_audit": resolve_user_input_echo_audit(payload),
        # Alias keys for test convenience and v2 callers that prefer flat access
        **verdict_aliases,
    }


# =============================================================================
# Public surface
# =============================================================================


class RegistryV2Router:
    """Singleton-style router: loads + validates all 16 rule files at
    construction; ``route_case(payload)`` runs the 6-step algorithm.

    Raises at construction on any load/validation failure (with the file path
    in the message). Per task spec, this is a fatal startup error — the shim
    refuses to operate against a partial registry.
    """

    def __init__(
        self,
        rules_dir: Path | str = _DEFAULT_RULES_DIR,
        expected_files: frozenset[str] | None = _EXPECTED_RULE_FILES,
    ) -> None:
        """Construct a router against ``rules_dir``.

        ``expected_files`` defaults to the 16 production family files; the
        constructor errors if any are missing. Pass ``expected_files=None`` to
        glob ``*.json`` instead — this exists for synthetic ``tmp_path`` test
        fixtures and must not be used in production.
        """
        self._rules_dir = Path(rules_dir)
        self._rules: list[Rule] = _load_all_rulesets(self._rules_dir, expected_files)
        _audit_pid_coverage(self._rules)

    @property
    def rules(self) -> list[Rule]:
        """Read-only view of the loaded rules (used by tests)."""
        return list(self._rules)

    def route_case(self, payload: dict[str, Any]) -> dict[str, Any]:
        output, _diagnostics = self.route_case_with_diagnostics(payload)
        return output

    def route_case_with_diagnostics(
        self, payload: dict[str, Any]
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        obs_raw = _build_observation(payload)
        obs = _build_observation(_withhold_invalid_gas(payload))  # T-AUD-672 D7: invalid gas withheld

        def rule_obs(rule: Rule) -> _Observation:
            return obs_raw if rule.fault_family is FaultFamily.INVALID_INPUT else obs

        non_starter_gate = _non_starter_gate(payload)
        block_test_bad = _block_test_positive(payload)  # T-AUD-1281
        nf001_limits = _nf001_high_idle_limits(self._rules)  # T-AUD-1263
        scored: list[tuple[Rule, float]] = []
        pruned_rules: list[dict[str, str]] = []
        for rule in self._rules:
            if non_starter_gate and rule.fault_family is not FaultFamily.NON_STARTER:
                # T-COMA-1: a will_not_start session is decided by the non_starter
                # family only; gas, OBD and DTC data stay evidence for those rules.
                pruned_rules.append(
                    {
                        "rule_id": rule.rule_id,
                        "prune_reason": _PRUNE_REASON_FAMILY_GATE,
                        "failed_gating_key": _GATING_KEY_WILL_NOT_START,
                    }
                )
                continue
            if _hardware_gate(rule, payload):
                pruned_rules.append(
                    {
                        "rule_id": rule.rule_id,
                        "prune_reason": _PRUNE_REASON_HARDWARE_GATE,
                        "failed_gating_key": _GATING_KEY_GDI,
                    }
                )
                continue
            if _catalyst_gate(rule, payload):
                pruned_rules.append(
                    {
                        "rule_id": rule.rule_id,
                        "prune_reason": _PRUNE_REASON_HARDWARE_GATE,
                        "failed_gating_key": _GATING_KEY_NO_CATALYST,
                    }
                )
                continue
            if _vpwr_gate(rule, payload):
                pruned_rules.append(
                    {
                        "rule_id": rule.rule_id,
                        "prune_reason": _PRUNE_REASON_FAMILY_GATE,
                        "failed_gating_key": _GATING_KEY_VPWR,
                    }
                )
                continue
            if block_test_bad and rule.fault_family is FaultFamily.NO_FAULT:  # T-AUD-1281
                pruned_rules.append(
                    {
                        "rule_id": rule.rule_id,
                        "prune_reason": _PRUNE_REASON_FAMILY_GATE,
                        "failed_gating_key": _GATING_KEY_BLOCK_TEST,
                    }
                )
                continue
            s = _score_rule(rule, rule_obs(rule))
            if s is not None:
                scored.append((rule, s))
            else:
                # FT-3: attribute the prune reason for trace-only telemetry.
                # _prune_attribution is the complement of _score_rule_raw's firing
                # test. None from it here means the rule fires on its own rows and a
                # C2-C9 override branch suppressed it (T-AUD-111).
                attribution = _prune_attribution(rule, rule_obs(rule)) or (_PRUNE_REASON_OVERRIDE, _GATING_KEY_SIGNAL_PACK)
                prune_reason, failed_gating_key = attribution
                pruned_rules.append(
                    {
                        "rule_id": rule.rule_id,
                        "prune_reason": prune_reason,
                        "failed_gating_key": failed_gating_key,
                    }
                )
        # T-AUD-364: rank on the lifted score; report at most each rule's cap.
        caps = {rule.rule_id: _report_cap(rule, rule_obs(rule)) for rule, _ in scored}
        winner = _apply_competition(scored, obs)
        ranked = _rank_with_evidence_tiebreak(scored, obs)
        diagnostics = {
            "scored_rules": [
                {
                    "rule_id": rule.rule_id,
                    "fault_family": rule.fault_family.value,
                    "score": score,
                    "report_cap": caps[rule.rule_id],  # consumer: fault_atlas_router._reported_score
                }
                for rule, score in ranked
            ],
            "pruned_rules": pruned_rules,
            "winner_rule_id": winner[0].rule_id if winner is not None else "__NONE__",
        }
        reported = (winner[0], min(winner[1], caps[winner[0].rule_id])) if winner is not None else None
        stored_codes = tuple(dict.fromkeys([*obs.dtcs, *obs.permanent_dtcs]))
        rail_bad = _rail_out_of_band(payload)  # T-AUD-1127
        out = _translate_to_output(
            reported,
            payload,
            non_starter_gate,
            _reads_healthy(obs, nf001_limits) and not rail_bad and not block_test_bad,
            stored_codes,
            _open_signs(obs, nf001_limits)
            + ((_RAIL_SIGN,) if rail_bad else ())
            + ((_BLOCK_TEST_SIGN,) if block_test_bad else ()),
        )
        return out, diagnostics

    def render_ranked_rule(
        self,
        payload: dict[str, Any],
        rule_id: str,
        score: float,
    ) -> dict[str, Any]:
        """Translate a COMLab post-rank winner through the canonical v2 renderer."""
        for rule in self._rules:
            if rule.rule_id == rule_id:
                return _translate_to_output((rule, score), payload)
        raise KeyError(f"Unknown registry rule_id for post-rank render: {rule_id}")


# Module-level singleton. Lazily instantiated so importing this module does NOT
# read the rules dir as a side effect; ``COMLab/.../fault_atlas_router.py`` can
# import ``route_case`` without paying load cost on the v1 default path.
_DEFAULT_ROUTER: RegistryV2Router | None = None


def route_case(payload: dict[str, Any]) -> dict[str, Any]:
    """Module-level entry point. Lazily constructs the default router on first
    call; subsequent calls reuse it. Safe across the harness (rules are
    immutable; the router is read-only after construction).
    """
    global _DEFAULT_ROUTER
    if _DEFAULT_ROUTER is None:
        _DEFAULT_ROUTER = RegistryV2Router()
    return _DEFAULT_ROUTER.route_case(payload)


def route_case_with_diagnostics(
    payload: dict[str, Any]
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Route a case and return trace-only diagnostics for COMLab spans."""
    global _DEFAULT_ROUTER
    if _DEFAULT_ROUTER is None:
        _DEFAULT_ROUTER = RegistryV2Router()
    return _DEFAULT_ROUTER.route_case_with_diagnostics(payload)


def render_ranked_rule(
    payload: dict[str, Any],
    rule_id: str,
    score: float,
) -> dict[str, Any]:
    """Render a COMLab-re-ranked v2 winner without duplicating shim translation."""
    global _DEFAULT_ROUTER
    if _DEFAULT_ROUTER is None:
        _DEFAULT_ROUTER = RegistryV2Router()
    return _DEFAULT_ROUTER.render_ranked_rule(payload, rule_id, score)


__all__ = [
    "NON_STARTER_NO_RULE_CODE",
    "RegistryV2Router",
    "render_ranked_rule",
    "route_case",
    "route_case_with_diagnostics",
    "HealthConfirmationState",
]
