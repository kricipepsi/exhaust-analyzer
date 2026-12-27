"""OrchestratorIngestionPayload — the single JSON contract for inbound data.

This is the boundary between the four upstream labs (VINLab, GasLab,
OBD Live Lab, DTC Lab) and ComLab. Every lab is responsible for producing a
slice of this payload that conforms to its schema; ComLab does the rest.

Source: OrchestratorLabBP.md lines 731-833.

Status: v0.1 skeleton — class scaffolds only. Field types and validators are
declared but no business logic yet. Phase 1 fills the validators.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any, Literal

from pydantic import UUID4, BaseModel, Field, field_validator, model_validator

from comlab.schemas.vocabulary import (
    DTC_REGEX,
    ChemicalSignature,
    DownstreamTrimRole,
    DTCRoutingTag,
    EngineStateBucket,
    FuelDeliveryType,
    FuelSystemStatus,
    HistoricalFaultContext,
    Horizon,
    Mode06MonitorState,
    SampleValidity,
    TrimAnalyticsGate,
    VinConfidence,
)


class SessionMetadata(BaseModel):
    """Per-session context. Cylinder count and horizon come from Script 1."""

    session_id: UUID4
    vin_dna_string: str = Field(..., min_length=17, max_length=17)  # wiki: 10_decode_scope_rules.md §10.1
    resolved_horizon: str  # "HORIZON_LEGACY" | "HORIZON_ADAPTIVE" | "HORIZON_MODERN"
    cylinder_count: int = Field(..., ge=2, le=12)  # wiki: 02_lab_input_contract.md §7
    schema_version: str = Field(default="1.0", pattern=r"^\d+\.\d+$")  # lld: §6.3 — MIN_SUPPORTED_SCHEMA_VERSION gate
    vin_confidence: VinConfidence = Field(default=VinConfidence.HIGH)  # lld: §10 — ERR-ABORT-004 gate
    fuel_delivery_type: FuelDeliveryType | None = None
    # T-COMA-18 (F-C1-6): VIN decode; None = not sent. consumer: registry/integration_shim.py::_hardware_gate
    engine_displacement_liters: float | None = Field(default=None, gt=0, le=10.0)  # wiki: 02_lab_input_contract.md §7
    # T-AUD-393: real VIN decode only; None = unknown. consumer: registry/integration_shim.py::_resolve_derived
    cylinder_count_decoded: int | None = Field(default=None, ge=2, le=12)  # wiki: 02_lab_input_contract.md §7
    # T-AUD-407: real VIN decode only; None = unknown (cylinder_count above carries wired's `or 4`).

    @field_validator("resolved_horizon", mode="before")
    @classmethod
    def _known_horizon(cls, value: Any) -> str:
        """Upper-case the era and reject an unknown one; never default it to MODERN (T-COMA-19, F-C1-15)."""
        era = str(getattr(value, "value", value)).strip().upper()
        if era not in {h.value for h in Horizon}:
            raise ValueError(f"resolved_horizon {value!r} is not HORIZON_LEGACY, HORIZON_ADAPTIVE or HORIZON_MODERN")
        return era


class GasLabPayload(BaseModel):
    """Output fragment produced by the GasLab module (gas_lab_fresh package).

    ``chemical_state`` is a canonical fault label: a ``ChemicalSignature`` value (T-AUD-778 D6, D8).
    ``sample_validity`` is the triangle-gate verdict consumed by COMLab's
    lab-pipeline aggregator Stage A fatal gate (ERR-ABORT-001 when INVALID).
    """

    chemical_state: str
    gas_co: float = Field(..., ge=0.0, le=15.0)  # wiki: 02_lab_input_contract.md §1
    gas_hc: int = Field(..., ge=0, le=30000)  # wiki: 02_lab_input_contract.md §1
    gas_co2: float = Field(..., ge=0.0, le=22.0)  # wiki: 02_lab_input_contract.md §1 — added v1.1, 2026-05-19
    gas_o2: float = Field(..., ge=0.0, le=22.0)  # wiki: 02_lab_input_contract.md §1
    gas_nox: int = Field(..., ge=0, le=5000)  # wiki: 02_lab_input_contract.md §1 — added v1.1, 2026-05-19
    lambda_chem: float = Field(..., ge=0.5, le=2.5)  # wiki: 02_lab_input_contract.md §1
    sample_validity: SampleValidity
    lambda_measured: float | None = Field(
        default=None, ge=0.5, le=2.0  # wiki: 02_lab_input_contract.md §1
    )  # vocab: GAS_VOCABULARY §2/§6 — optional directly-measured analyser λ;
       # consumer: perception_contradiction.select_perception_lambda (T-FX-7 no-OBD path)
    high_idle_hc: int | None = Field(
        default=None, ge=0, le=30000  # wiki: 02_lab_input_contract.md §1
    )  # planning/OilburnCases.md §P_NEW_11/§P_NEW_13 (PCV/turbo); consumer: R3b PID resolver
    high_idle_co: float | None = Field(
        default=None, ge=0.0, le=15.0  # wiki: 02_lab_input_contract.md §1
    )  # planning/OilburnCases.md §P_NEW_11/§P_NEW_13 (PCV/turbo); consumer: R3b PID resolver
    # high_idle_co2/o2/nox are not mirrored: no COMLab or registry reader (F-C4-5, T-AUD-4p).
    high_idle_lambda: float | None = Field(
        default=None, ge=0.5, le=2.5  # wiki: 02_lab_input_contract.md §1
    )  # planning/OilburnCases.md §P_NEW_11/§P_NEW_13 (PCV/turbo); consumer: R3b PID resolver
    lambda_combustion: float | None = Field(
        default=None, ge=0.5, le=2.5  # wiki: 02_lab_input_contract.md §1
    )  # vocab: GAS_VOCABULARY §6 — combustion λ, HC left out (RULING_22_23 023-Q02); consumer: registry MW-009 (T-AUD-1061)
    # decel_co_pct is not mirrored: no reader since T-AUD-203 (CK0285); pydantic ignores it when sent.
    block_test_passed: bool = False  # consumer: registry/integration_shim._block_test_positive (T-AUD-1281)

    @field_validator("chemical_state")
    @classmethod
    def _chemical_state_is_signature(cls, v: str) -> str:
        """T-AUD-778 D6: refuse a label outside ChemicalSignature; the field stays a plain ``str``."""
        if v not in ChemicalSignature.__members__.values():
            raise ValueError(f"chemical_state {v!r} is not a ChemicalSignature value")
        return v


# ---------------------------------------------------------------------------
# DTCLab mirror types — JSON-only boundary, no cross-lab imports
# ---------------------------------------------------------------------------


class FreezeFrameRecord(BaseModel):
    """Mode $02 freeze-frame snapshot captured at DTC confirmation.

    Mirror of DTCLab's ``FreezeFrameRecord`` (JSON-only boundary).
    12 mandatory PIDs (§12.1), 7 optional extended PIDs (§12.2),
    7 derived symptom flags (§12.3).

    Source: DTC_VOCABULARY.md §12.
    """

    # -- mandatory PIDs (§12.1) --------------------------------------------

    calculated_load_pct: float = Field(ge=0.0, le=100.0)  # wiki: 02_freeze_frame_validity.md §2.2
    engine_rpm: int = Field(ge=0)
    coolant_temp_c: float
    short_term_ft1: float
    long_term_ft1: float
    manifold_pressure_kpa: float = Field(ge=0.0)
    vehicle_speed_kmh: int = Field(ge=0)
    ignition_advance_deg: float
    intake_air_temp_c: float
    maf_gps: float = Field(ge=0.0)
    throttle_pos_pct: float = Field(ge=0.0, le=100.0)  # wiki: OBDLab_KG_Wiki.md §3.1
    fuel_system_status: FuelSystemStatus

    # -- extended PIDs (§12.2, all optional) -------------------------------

    short_term_ft2: float | None = None
    long_term_ft2: float | None = None
    o2_voltage_b1s1: float | None = None
    barometric_pressure_kpa: float | None = None
    commanded_egr_pct: float | None = None
    run_time_since_start_sec: int | None = None
    fuel_level_pct: float | None = None

    # -- derived symptom flags (§12.3) -------------------------------------

    ff_open_loop_at_fault: bool = False
    ff_load_high_at_low_rpm: bool = False
    ff_ect_warmup: bool = False
    ff_iat_ect_biased: bool = False
    ff_timing_retard_severe: bool = False
    ff_codes_cleared_invalidated: bool = False
    ff_fuel_spark_cut_at_crank: bool = False
    # consumer: fault_atlas_router no-start branch — T-COMV2-NOSTART-1


class Mode06MonitorResult(BaseModel):
    """Single Mode $06 on-board monitor test result.

    Mirror of DTCLab's ``Mode06MonitorResult`` (JSON-only boundary).

    Source: DTC_VOCABULARY.md §13.
    """

    monitor_id: str = Field(pattern=r"^MID_[0-9A-F]{2}_TID_[0-9A-F]{2}$")
    state: Mode06MonitorState
    margin_pct: float
    target_component: str


class DTCLabPayload(BaseModel):
    """Output fragment from the DTC Lab — full payload.

    Replaces the v0.1 stub (active_mil + confirmed_dtcs only). Every field
    has a named consumer in ``fault_atlas_router.py`` §4 Stage B or COMLab
    confidence scoring.

    Source: DTC_VOCABULARY.md §11.
    """

    active_mil: bool
    mil_flashing: bool
    confirmed_dtcs: list[str] = Field(default_factory=list)
    pending_dtcs: list[str] = Field(default_factory=list)
    permanent_dtcs: list[str] = Field(default_factory=list)
    routing_tags: list[DTCRoutingTag] = Field(default_factory=list)
    mode_06_monitors: dict[str, Mode06MonitorResult] = Field(default_factory=dict)
    historical_fault_context: HistoricalFaultContext
    freeze_frame: FreezeFrameRecord

    # -- validators --------------------------------------------------------

    @field_validator("confirmed_dtcs", "pending_dtcs", "permanent_dtcs")
    @classmethod
    def _validate_dtc_list(cls, v: list[str]) -> list[str]:
        """Every DTC string must match DTC_REGEX (wiki: DTC_VOCABULARY §2.3)."""
        compiled = re.compile(DTC_REGEX)
        for code in v:
            if not compiled.fullmatch(code):
                raise ValueError(
                    f"DTC {code!r} does not match {DTC_REGEX} (ERR-CONTRACT-001)"
                )
        return v


class OBDLiveDataPayload(BaseModel):
    """Output fragment from the OBD Live Lab.

    Carries the computed analytics fields OBDLab produces and COMLab's
    fault-atlas router consumes. It also mirrors the raw bank 1 and bank 2 trims
    (``shrtft1``/``longft1``/``shrtft2``/``longft2``, T-AUD-569) beside the aggregated
    ``total_trim_correction_delta`` — COMLab does not re-aggregate what OBDLab
    already owns (T-AUD-912).

    Consumers (F-C4-5, T-AUD-4p). ``FaultAtlasRouter.route()`` runs the registry-v2 path
    only; the v1 loop (``execute_triage_loop``) was retired in T-AUD-163:
      - trim_analytics_gate → registry/integration_shim._resolve_single_source drops live trims when blocked (v2)
      - fuel_system_status → registry/integration_shim._open_loop; _resolve_single_source drops live trims when it reports open loop (v2, T-COMA-13)
    """

    engine_warmed: bool
    total_trim_correction_delta: float = Field(..., ge=-200.0, le=198.44)  # wiki: 02_lab_input_contract.md §2
    # SAE J1979 PIDs 06-09: (A-128)*100/128 = -100 .. +99.22 %; two railed trims
    # sum to [-200.0, 198.44] (T-AUD-24a, amends T-W-6). The consumer
    # (fault_atlas_router trim-evidence scoring) gates on railed-trim patterns.
    control_module_voltage_v: float | None = Field(
        default=None, ge=0.0, le=18.0  # wiki: 02_lab_input_contract.md §2a
    )  # consumer: perception_contradiction.detect — T-COMV2-VPWR-GATE-1
    shrtft1: float | None = Field(
        default=None, ge=-100.0, le=99.22  # wiki: 02_lab_input_contract.md §2
    )  # SAE J1979 PID 06 (T-AUD-24a, amends T-W-6); consumer: SF-008, EF-001/002/003
    longft1: float | None = Field(
        default=None, ge=-100.0, le=99.22  # wiki: 02_lab_input_contract.md §2
    )  # SAE J1979 PID 07 (T-AUD-24a, amends T-W-6); consumer: SF-008, EF-001/002/003
    shrtft2: float | None = Field(
        default=None, ge=-100.0, le=99.22  # wiki: 02_lab_input_contract.md §2
    )  # SAE J1979 PID 08/09 (bank 2); consumer: registry LC-001 (T-AUD-569)
    longft2: float | None = Field(
        default=None, ge=-100.0, le=99.22  # wiki: 02_lab_input_contract.md §2
    )  # SAE J1979 PID 08/09 (bank 2); consumer: registry LC-001 (T-AUD-569)
    mass_airflow_gps: float | None = Field(
        default=None, ge=0.0, le=655.35
    )  # OBDLab_KG_Wiki; consumer: SF-004
    coolant_temp_c: float | None = Field(
        default=None, ge=-40.0, le=140.0
    )  # OBDLab_KG_Wiki; consumer: SF-006
    normalized_obd_lambda: float | None = Field(
        default=None, ge=0.7, le=1.3  # wiki: 02_lab_input_contract.md §2
    )  # lld: §3.2 — None when OBD channel absent (legacy/Euro 1-2 no-OBD sessions)
    o2_reading_is_zone: bool = False
    # consumer: perception_contradiction.detect — True when OBD lambda comes from a narrowband / NB-sim zone mapping
    rpm_state_bucket: EngineStateBucket
    trim_analytics_gate: TrimAnalyticsGate
    fuel_system_status: FuelSystemStatus | None = None
    # consumer: registry/integration_shim._open_loop (v2, T-COMA-13); the v1 fuel-system gate (enable_fuelsys_gate) is deleted
    # maf_status/map_status are not mirrored: no COMLab or registry reader (F-C4-5, T-AUD-4p).
    catalyst_index_ratio: float | None = Field(default=None, ge=0.0)
    stft_idle_pct: float | None = Field(default=None, ge=-100.0, le=99.22)  # wiki: OBD_VOCABULARY §2
    ltft_idle_pct: float | None = Field(default=None, ge=-100.0, le=99.22)  # wiki: OBD_VOCABULARY §2
    stft_2500_pct: float | None = Field(default=None, ge=-100.0, le=99.22)  # wiki: OBD_VOCABULARY §2
    ltft_2500_pct: float | None = Field(default=None, ge=-100.0, le=99.22)  # wiki: OBD_VOCABULARY §2
    mode06_o2_response_margin_pct: float | None = Field(default=None, ge=-100.0, le=100.0)  # wiki: 02_lab_input_contract.md §7
    # consumer: registry integration_shim SensorDynamicsState O2_LAZY_OR_BIASED branch — T-V3-P4-C6B
    maf_actual_calc_delta_pct_idle: float | None = Field(default=None)
    # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch — T-V3-P4-C6B
    maf_actual_calc_delta_pct_2500: float | None = Field(default=None)
    # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch — T-V3-P4-C6B
    maf_gps_idle: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch — T-V3-P4-C6B
    maf_gps_2500: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch — T-V3-P4-C6B
    calc_airflow_gps_idle: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch — T-V3-P4-C6B
    calc_airflow_gps_2500: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch — T-V3-P4-C6B
    koeo_map_baro_delta_kpa: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch — T-V3-P4-C3B
    module_voltage_loaded_v: float | None = Field(default=None, ge=0.0, le=18.0)  # wiki: 02_lab_input_contract.md §7
    # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch — T-V3-P4-C3B
    dlc_signal_ground_drop_v: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch — T-V3-P4-C3B
    bidirectional_fuel_response_ok_bool: bool | None = Field(default=None)
    # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch — T-V3-P4-C3B
    stft_load_pct: float | None = Field(default=None, ge=-100.0, le=99.22)  # wiki: OBD_VOCABULARY §2
    # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
    ltft_load_pct: float | None = Field(default=None, ge=-100.0, le=99.22)  # wiki: OBD_VOCABULARY §2
    # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
    calc_load_wot_pct: float | None = Field(default=None, ge=0.0, le=100.0)  # wiki: 02_lab_input_contract.md §7
    # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
    fuel_rail_pressure_load_kpa: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim LeanRootCauseState branch — T-AUD-329
    fuel_rail_pressure_desired_load_kpa: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
    wideband_lambda_wot: float | None = Field(default=None, ge=0.0)
    # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
    # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
    co2_idle_pct: float | None = Field(default=None)
    # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
    tailpipe_o2_elevation_pct: float | None = Field(default=None)
    # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
    downstream_o2_v: float | None = Field(default=None)
    # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
    propane_trim_shift_pct: float | None = Field(default=None)
    readiness_supported_complete_bool: bool | None = Field(default=None)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    stored_dtc_count: int | None = Field(default=None, ge=0)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    pending_dtc_count: int | None = Field(default=None, ge=0)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    permanent_dtc_count: int | None = Field(default=None, ge=0)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    mode06_min_margin_pct: float | None = Field(default=None)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    warmup_cycles_since_clear: int | None = Field(default=None, ge=0)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    miles_since_clear: int | None = Field(default=None, ge=0)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    clear_counters_unsupported_bool: bool | None = Field(default=None)
    # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B

    @field_validator(
        "stored_dtc_count",
        "pending_dtc_count",
        "permanent_dtc_count",
        "warmup_cycles_since_clear",
        "miles_since_clear",
        mode="before",
    )
    @classmethod
    def _counter_not_bool(cls, v: Any) -> Any:
        """T-AUD-778 D5: a bool is not a count (composition.py::_parse_bounded_number rejects it too)."""
        if isinstance(v, bool):
            raise ValueError("a C9 counter must be a whole number, not a bool")
        return v


class UserInputEchoFieldGroup(BaseModel):
    """One wizard screen's worth of typed values.

    Consumer: PRD §5.5 — render echo audit on Screen 6.

    Source: lld: §3.3.
    """

    screen_id: Literal["vehicle_context", "gas", "obd", "dtc"]  # lld: §3.3
    label: str  # lld: §3.3
    fields: dict[str, Any]  # lld: §3.3 — key = wizard field name, value = raw typed value or None


class UserInputEchoAudit(BaseModel):
    """COMLab-emitted pass-through audit of wizard inputs.

    COMLab does not generate the echo — it carries it through verbatim.
    If omitted, Stage D emits a sentinel with submitted_at=<now> and groups=[].

    Consumer: PRD §5.5 — render echo audit on Screen 6.

    Source: lld: §3.3.
    """

    submitted_at: datetime  # lld: §3.3
    groups: list[UserInputEchoFieldGroup]  # lld: §3.3


class OrchestratorInboundRequest(BaseModel):
    """The complete ingestion payload accepted by ComLab.

    This is the only inbound schema. Adapters produce instances of this;
    callers using raw JSON validate against it.
    """

    metadata: SessionMetadata
    gas_lab_output: GasLabPayload | None = None  # T-COMA-2: None only for a will_not_start session
    obd_live_data: OBDLiveDataPayload | None = None
    dtc_lab_output: DTCLabPayload | None = None
    symptom_dna: dict = Field(default_factory=dict)
    downstream_trim_role: DownstreamTrimRole = Field(default=DownstreamTrimRole.NONE)  # lld: §3.2 — no wiki source (cited O2_MODEL_STRATEGY.md does not exist; T-AUD-772); populated by T-FX-10
    has_catalyst: bool = True  # lld: §3.2 — wiki: 02_lab_input_contract.md (has_catalyst row); populated by T-FX-11
    downstream_o2_present: bool | None = None
    # T-AUD-1000 — additive; None reads as False.
    # consumer: comlab/core/fault_atlas_router.py:FaultAtlasRouter.route -> PowerLossAnalytics.compute
    user_input_echo_audit: UserInputEchoAudit | None = None  # lld: §3.2 -- pass-through from assembler

    @model_validator(mode="after")
    def _gas_required_unless_non_starter(self) -> "OrchestratorInboundRequest":
        """GASLab output may be absent only when the engine will not start (T-COMA-2; wiki 07 RULE_LAB_SUPPRESSION)."""
        if self.gas_lab_output is None:
            env = self.symptom_dna.get("environmental_conditions") or {}
            if env.get("engine_state") != "will_not_start":
                raise ValueError("gas_lab_output is required unless engine_state is will_not_start")
        return self
