"""Unit tests for FaultAtlasRouter Stage B.

Covers T-P6-3 success criteria:
- _load_registry() loads + validates at boot
- evaluate_operator() handles all 7 operators
- _prune_candidates() filters by horizon, chemistry
- apply_catalyst_damage_override() forces CRITICAL on P030x + flashing MIL
- route() end-to-end assembly
- Per-family fixtures route to correct fault_id
"""

from __future__ import annotations

from contextlib import AbstractContextManager
from typing import Any
from uuid import uuid4

import pytest

import comlab.core.fault_atlas_router as router_module  # noqa: F401  # kept per T-AUD-155 R2a
import comlab.core.lab_pipeline_aggregator as aggregator_module
from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import (
    FaultAtlasRouter,
    RegistryRow,
)
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import (
    DTCLabPayload,
    FreezeFramePIDs,
    FreezeFrameRecord,
    GasLabPayload,
    Mode06MonitorResult,
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
    SessionMetadata,
)
from comlab.schemas.response import OrchestratorFinalUIOutput
from comlab.schemas.vocabulary import (
    DTCRoutingTag,
    EngineStateBucket,
    FuelSystemStatus,
    HistoricalFaultContext,
    Mode06MonitorState,
    NodeMAFStatus,
    NodeMAPStatus,
    O2FailureMode,
    SampleValidity,
    TrimAnalyticsGate,
    VEValidity,
    VinConfidence,
)


# ---------------------------------------------------------------------------
# Module-scoped fixtures
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def router_v2(registry_path) -> FaultAtlasRouter:
    kg = FaultAtlasKG()
    analytics = PowerLossAnalytics()
    return FaultAtlasRouter(str(registry_path), kg, analytics)


@pytest.fixture(scope="module")
def kg() -> FaultAtlasKG:
    return FaultAtlasKG()


# ---------------------------------------------------------------------------
# Helpers — build test payloads
# ---------------------------------------------------------------------------


def _make_request(
    chemical_state: str = "NORMAL_OPERATION",
    gas_co: float = 0.1,
    gas_hc: int = 50,
    gas_o2: float = 0.3,
    lambda_chem: float = 1.0,
    horizon: str = "HORIZON_MODERN",
    cylinder_count: int = 4,
    confirmed_dtcs: list[str] | None = None,
    active_mil: bool = False,
    mil_flashing: bool = False,
    routing_tags: list[DTCRoutingTag] | None = None,
    short_term_ft1: float = 0.0,
    long_term_ft1: float = 0.0,
    manifold_pressure_kpa: float = 100.0,
    coolant_temp_c: float = 85.0,
    calculated_load_pct: float = 0.0,
    o2_voltage_b1s1: float | None = None,
    barometric_pressure_kpa: float | None = 101.3,
    obd_shrtft1: float | None = None,
    obd_longft1: float | None = None,
    obd_mass_airflow_gps: float | None = 0.0,
    obd_coolant_temp_c: float | None = None,
    obd_o2_voltage: float | None = None,
    obd_o2_downstream: float | None = None,
    per_bank_trim_delta: float | None = None,
    total_trim_correction_delta: float = 0.0,
    total_trim_correction_delta_b2: float | None = None,
    normalized_obd_lambda: float | None = 1.0,
    lambda_perception_delta: float | None = None,
) -> OrchestratorInboundRequest:
    """Build a minimal OrchestratorInboundRequest for router tests."""
    if obd_shrtft1 is None:
        obd_shrtft1 = short_term_ft1
    if obd_longft1 is None:
        obd_longft1 = long_term_ft1
    if obd_coolant_temp_c is None:
        obd_coolant_temp_c = coolant_temp_c

    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon=horizon,
            cylinder_count=cylinder_count,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state=chemical_state,
            gas_co=gas_co,
            gas_hc=gas_hc,
            gas_co2=14.5,
            gas_o2=gas_o2,
            gas_nox=10,
            lambda_chem=lambda_chem,
            sample_validity=SampleValidity.VALID,
        ),
        obd_live_data=OBDLiveDataPayload(
            engine_warmed=True,
            total_trim_correction_delta=total_trim_correction_delta,
            total_trim_correction_delta_b2=total_trim_correction_delta_b2,
            lambda_perception_delta=lambda_perception_delta,
            per_bank_trim_delta=per_bank_trim_delta,
            normalized_obd_lambda=normalized_obd_lambda,
            ve_pct=72.0,
            ve_validity=VEValidity.VALID,
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
            o2_failure_mode=O2FailureMode.STUCK_LEAN,
            maf_status=NodeMAFStatus.REAL_SENSOR_FEED,
            map_status=NodeMAPStatus.REAL_SENSOR_FEED,
            shrtft1=obd_shrtft1,
            longft1=obd_longft1,
            mass_airflow_gps=obd_mass_airflow_gps,
            coolant_temp_c=obd_coolant_temp_c,
            freeze_frame_pids=FreezeFramePIDs(
                calculated_engine_load_pct=0.0,
                freeze_frame_engine_rpm=0,
                o2_voltage=obd_o2_voltage,
                o2_downstream=obd_o2_downstream,
            ),
        ),
        dtc_lab_output=DTCLabPayload(
            active_mil=active_mil,
            mil_flashing=mil_flashing,
            confirmed_dtcs=confirmed_dtcs or [],
            pending_dtcs=[],
            permanent_dtcs=[],
            routing_tags=routing_tags or [],
            mode_06_monitors={},
            historical_fault_context=HistoricalFaultContext.UNKNOWN,
            freeze_frame=FreezeFrameRecord(
                calculated_load_pct=calculated_load_pct,
                engine_rpm=0,
                coolant_temp_c=coolant_temp_c,
                short_term_ft1=short_term_ft1,
                long_term_ft1=long_term_ft1,
                manifold_pressure_kpa=manifold_pressure_kpa,
                vehicle_speed_kmh=0,
                ignition_advance_deg=10.0,
                intake_air_temp_c=20.0,
                maf_gps=0.0,
                throttle_pos_pct=0.0,
                fuel_system_status=FuelSystemStatus.OL,
                o2_voltage_b1s1=o2_voltage_b1s1,
                barometric_pressure_kpa=barometric_pressure_kpa,
            ),
        ),
        symptom_dna={},
    )


def _sanitized(
    request: OrchestratorInboundRequest,
    *,
    era_lambda_tolerance: float | None = None,
) -> dict:
    """Wrap a request in a minimal sanitized payload dict."""
    sanitized: dict[str, Any] = {"request": request}
    if era_lambda_tolerance is not None:
        sanitized["era_lambda_tolerance"] = era_lambda_tolerance
    return sanitized


class _RecordingSpan:
    """Minimal recording span used to assert router evidence events."""

    def __init__(self) -> None:
        self.events: list[tuple[str, dict[str, Any]]] = []
        self.attributes: dict[str, Any] = {}

    def __enter__(self) -> _RecordingSpan:
        return self

    def __exit__(self, *_args: object) -> None:
        return None

    def is_recording(self) -> bool:
        return True

    def set_attribute(self, name: str, value: Any) -> None:
        self.attributes[name] = value

    def add_event(
        self,
        name: str,
        attributes: dict[str, Any] | None = None,
    ) -> None:
        self.events.append((name, attributes or {}))


class _RecordingTracer:
    """Minimal tracer retaining spans by name."""

    def __init__(self) -> None:
        self.spans: dict[str, _RecordingSpan] = {}

    def start_as_current_span(self, name: str) -> AbstractContextManager[_RecordingSpan]:
        span = _RecordingSpan()
        self.spans[name] = span
        return span


# ===================================================================
# _load_registry — §4.2 step 1
# ===================================================================


def test_load_registry_populates_rules(router_v2: FaultAtlasRouter) -> None:
    """Registry loads at least the 3 starter rules + catalyst batches."""
    assert len(router_v2.registry) >= 3


def test_registry_rules_are_parsed(router_v2: FaultAtlasRouter) -> None:
    """Every loaded rule is a RegistryRow with required fields."""
    for row in router_v2.registry:
        assert isinstance(row, RegistryRow)
        assert row.fault_id.startswith("ERR-")
        assert len(row.target_horizons) >= 1
        assert row.cross_domain_matrix.gas_lab_state


def test_registry_remediation_map_loaded(router_v2: FaultAtlasRouter) -> None:
    """Remediation map is loaded from registry JSON."""
    assert len(router_v2._remediation_map) >= 3


def test_generate_remediation_returns_string(router_v2: FaultAtlasRouter) -> None:
    """Known fault_name returns a remediation string."""
    result = router_v2.generate_remediation("stuck_open_egr_valve")
    assert "EGR" in result


def test_generate_remediation_unknown_returns_empty(router_v2: FaultAtlasRouter) -> None:
    """Unknown fault_name returns empty string."""
    result = router_v2.generate_remediation("nonexistent_fault")
    assert result == ""


# ===================================================================
# evaluate_operator — §4.2 step 6
# ===================================================================


class TestOperatorEvaluator:
    """All 7 operators from LLD §6.4."""

    def test_equals_match(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("EQUALS", 5.0, 5.0)

    def test_equals_mismatch(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("EQUALS", 5.0, 3.0)

    def test_in_range_inside(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("IN_RANGE", 35.0, [30.0, 50.0])

    def test_in_range_below(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("IN_RANGE", 20.0, [30.0, 50.0])

    def test_in_range_above(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("IN_RANGE", 60.0, [30.0, 50.0])

    def test_in_range_boundary(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("IN_RANGE", 30.0, [30.0, 50.0])
        assert FaultAtlasRouter.evaluate_operator("IN_RANGE", 50.0, [30.0, 50.0])

    def test_greater_than_true(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("GREATER_THAN", 20.0, 15.0)

    def test_greater_than_false(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN", 10.0, 15.0)

    def test_greater_than_equal_is_false(self) -> None:
        """GREATER_THAN is strict — equality does NOT pass."""
        assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN", 15.0, 15.0)

    def test_less_than_true(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("LESS_THAN", 50.0, 75.0)

    def test_less_than_false(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("LESS_THAN", 100.0, 75.0)

    def test_less_than_or_equal_match(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("LESS_THAN_OR_EQUAL", -23.0, -23.0)

    def test_less_than_or_equal_below(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("LESS_THAN_OR_EQUAL", -30.0, -23.0)

    def test_less_than_or_equal_above(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("LESS_THAN_OR_EQUAL", -10.0, -23.0)

    def test_greater_than_or_equal_match(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("GREATER_THAN_OR_EQUAL", 10.0, 10.0)

    def test_greater_than_or_equal_above(self) -> None:
        assert FaultAtlasRouter.evaluate_operator("GREATER_THAN_OR_EQUAL", 15.0, 10.0)

    def test_greater_than_or_equal_below(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN_OR_EQUAL", 5.0, 10.0)

    def test_deviates_from_target_scalar(self) -> None:
        """DEVIATES_FROM_TARGET with scalar value uses 10% tolerance."""
        assert FaultAtlasRouter.evaluate_operator(
            "DEVIATES_FROM_TARGET", 15.0, 10.0
        )  # 15.0 deviates > 1.0 from target 10.0

    def test_deviates_from_target_within_tolerance(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator(
            "DEVIATES_FROM_TARGET", 10.5, 10.0
        )  # 10.5 within 1.0 of target 10.0

    def test_deviates_from_target_explicit_tolerance(self) -> None:
        """DEVIATES_FROM_TARGET with [target, tolerance] tuple."""
        assert FaultAtlasRouter.evaluate_operator(
            "DEVIATES_FROM_TARGET", 25.0, [20.0, 3.0]
        )
        assert not FaultAtlasRouter.evaluate_operator(
            "DEVIATES_FROM_TARGET", 22.0, [20.0, 3.0]
        )

    def test_none_runtime_value_returns_false(self) -> None:
        """Missing PID → cannot satisfy constraint."""
        assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN", None, 10.0)

    def test_unknown_operator_returns_false(self) -> None:
        assert not FaultAtlasRouter.evaluate_operator("BOGUS_OP", 5.0, 5.0)

    def test_list_runtime_value_returns_false(self) -> None:
        """Non-scalar runtime values cannot be compared."""
        assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN", [1.0, 2.0], 5.0)


def test_perception_axis_still_live(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The standard route still invokes the unchanged perception detector."""
    request = _make_request(
        normalized_obd_lambda=1.10,
        lambda_perception_delta=0.08,
    )
    baseline = LabPipelineAggregator().process(request)
    original_detect = aggregator_module.detect_perception_contradiction
    observed_results: list[Any] = []

    def recording_detect(*args: Any, **kwargs: Any) -> Any:
        result = original_detect(*args, **kwargs)
        observed_results.append(result)
        return result

    monkeypatch.setattr(
        aggregator_module,
        "detect_perception_contradiction",
        recording_detect,
    )
    observed = LabPipelineAggregator().process(request)

    assert len(observed_results) == 1
    assert (
        observed_results[0].bias_verdict.value
        == baseline.performance_analytics.o2_sensor_bias_verdict
    )
    assert observed.model_dump(
        exclude={"user_input_echo_audit"}
    ) == baseline.model_dump(exclude={"user_input_echo_audit"})


# ===================================================================
# apply_catalyst_damage_override — §4.2 step 7
# ===================================================================


def test_catalyst_override_triggers_on_p030x_flashing(
    router_v2: FaultAtlasRouter,
) -> None:
    """mil_flashing + P030x → CRITICAL_IMMEDIATE_STOP."""
    from comlab.schemas.response import PerformanceAnalytics

    req = _make_request(
        chemical_state="IGNITION_MISFIRE",
        horizon="HORIZON_MODERN",
        confirmed_dtcs=["P0302"],
        active_mil=True,
        mil_flashing=True,
    )
    analytics = PerformanceAnalytics(
        kinetic_power_loss_pct=15.0,
        catalyst_efficiency_index_pct=90.0,
        lambda_perception_delta=0.0,
        o2_sensor_bias_verdict=None,
        severity_level="WARNING_DEGRADED_PERFORMANCE",
    )
    result = router_v2.apply_catalyst_damage_override(
        None, req, analytics  # type: ignore[arg-type]  # verdict unused
    )
    assert result.severity_level == "CRITICAL_IMMEDIATE_STOP"


def test_catalyst_override_no_trigger_without_flashing(
    router_v2: FaultAtlasRouter,
) -> None:
    """P030x without mil_flashing does NOT trigger override."""
    from comlab.schemas.response import PerformanceAnalytics

    req = _make_request(
        chemical_state="IGNITION_MISFIRE",
        horizon="HORIZON_MODERN",
        confirmed_dtcs=["P0302"],
        active_mil=True,
        mil_flashing=False,
    )
    analytics = PerformanceAnalytics(
        kinetic_power_loss_pct=15.0,
        catalyst_efficiency_index_pct=90.0,
        lambda_perception_delta=0.0,
        o2_sensor_bias_verdict=None,
        severity_level="WARNING_DEGRADED_PERFORMANCE",
    )
    result = router_v2.apply_catalyst_damage_override(
        None, req, analytics  # type: ignore[arg-type]  # verdict unused
    )
    assert result.severity_level == "WARNING_DEGRADED_PERFORMANCE"


def test_catalyst_override_no_trigger_without_p030x(
    router_v2: FaultAtlasRouter,
) -> None:
    """mil_flashing without P030x does NOT trigger override."""
    from comlab.schemas.response import PerformanceAnalytics

    req = _make_request(
        chemical_state="IGNITION_MISFIRE",
        horizon="HORIZON_MODERN",
        confirmed_dtcs=["P0420"],  # catalyst DTC, not misfire
        active_mil=True,
        mil_flashing=True,
    )
    analytics = PerformanceAnalytics(
        kinetic_power_loss_pct=15.0,
        catalyst_efficiency_index_pct=90.0,
        lambda_perception_delta=0.0,
        o2_sensor_bias_verdict=None,
        severity_level="WARNING_DEGRADED_PERFORMANCE",
    )
    result = router_v2.apply_catalyst_damage_override(
        None, req, analytics  # type: ignore[arg-type]  # verdict unused
    )
    assert result.severity_level == "WARNING_DEGRADED_PERFORMANCE"


# ===================================================================
# route() — end-to-end assembly
# ===================================================================


def test_route_optimal_health_path(router_v2: FaultAtlasRouter) -> None:
    """When no rule fires, route() returns OPTIMAL_HEALTH."""
    req = _make_request(
        chemical_state="STOICHIOMETRIC_BURN",
        horizon="HORIZON_MODERN",
    )
    result = router_v2.route(_sanitized(req))
    assert isinstance(result, OrchestratorFinalUIOutput)
    assert not result.diagnostic_verdict.is_fault_detected
    assert result.diagnostic_verdict.fault_code == "OPTIMAL_HEALTH"


def test_route_populates_performance_analytics(router_v2: FaultAtlasRouter) -> None:
    """route() includes Stage D analytics in the output."""
    req = _make_request(
        chemical_state="IGNITION_MISFIRE",
        horizon="HORIZON_MODERN",
        confirmed_dtcs=["P0302"],
        active_mil=True,
        short_term_ft1=18.0,
    )
    result = router_v2.route(_sanitized(req))
    assert result.performance_analytics.kinetic_power_loss_pct >= 0.0


def test_route_populates_fault_enrichment(router_v2: FaultAtlasRouter) -> None:
    """route() includes KG enrichment for the winning fault."""
    req = _make_request(
        chemical_state="IGNITION_MISFIRE",
        horizon="HORIZON_MODERN",
        confirmed_dtcs=["P0302"],
        active_mil=True,
        short_term_ft1=18.0,
    )
    result = router_v2.route(_sanitized(req))
    assert result.fault_enrichment.component_group
    assert len(result.fault_enrichment.ui_remediation_steps) >= 1


# ===================================================================
# _resolve_pid
# ===================================================================


def test_obd_live_data_payload_mirrors_named_obd_evidence() -> None:
    """OBDLiveDataPayload carries the SF/EF evidence fields COMLab consumes."""
    payload = OBDLiveDataPayload(
        engine_warmed=True,
        total_trim_correction_delta=30.0,
        normalized_obd_lambda=1.0,
        ve_pct=72.0,
        ve_validity=VEValidity.VALID,
        rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
        trim_analytics_gate=TrimAnalyticsGate.VALID,
        o2_failure_mode=O2FailureMode.STUCK_LEAN,
        maf_status=NodeMAFStatus.REAL_SENSOR_FEED,
        map_status=NodeMAPStatus.REAL_SENSOR_FEED,
        shrtft1=20.0,
        longft1=10.0,
        mass_airflow_gps=3.6,
        manifold_vacuum_kpa=28.0,
        coolant_temp_c=59.0,
        freeze_frame_pids=FreezeFramePIDs(
            calculated_engine_load_pct=0.0,
            freeze_frame_engine_rpm=0,
            o2_voltage=0.08,
            o2_downstream=0.72,
        ),
    )

    assert payload.shrtft1 == 20.0
    assert payload.longft1 == 10.0
    assert payload.mass_airflow_gps == 3.6
    assert payload.manifold_vacuum_kpa == 28.0
    assert payload.coolant_temp_c == 59.0
    assert payload.freeze_frame_pids is not None
    assert payload.freeze_frame_pids.o2_voltage == 0.08
    assert payload.freeze_frame_pids.o2_downstream == 0.72


def test_obd_live_trim_payload_rejects_obd_rail_overflow() -> None:
    """Individual OBD fuel trims are bounded to SAE J1979 [-100.0, 99.22] %."""
    with pytest.raises(ValueError):
        OBDLiveDataPayload(
            engine_warmed=True,
            total_trim_correction_delta=128.0,
            normalized_obd_lambda=1.0,
            ve_pct=72.0,
            ve_validity=VEValidity.VALID,
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
            o2_failure_mode=O2FailureMode.STUCK_LEAN,
            maf_status=NodeMAFStatus.REAL_SENSOR_FEED,
            map_status=NodeMAPStatus.REAL_SENSOR_FEED,
            shrtft1=128.0,
            longft1=0.0,
            mass_airflow_gps=3.6,
            coolant_temp_c=59.0,
        )


# ===================================================================
# build_differential_siblings — already implemented, keep regression
# ===================================================================


def test_build_differential_siblings_from_kg_node(router_v2: FaultAtlasRouter, kg: FaultAtlasKG) -> None:
    """Existing method still works with KG nodes."""
    node = kg.resolve("ERR-RM-001")
    result = router_v2.build_differential_siblings(node)
    assert len(result) <= 5
    for sib in result:
        assert sib.source == "editor_curated"
        assert sib.fault_family
        assert sib.confidence_score is None


# ===================================================================
# T-FX-PURGE-5 — MODERN-only families absent from in-scope
# ===================================================================


class TestModernFamiliesAbsentInScope:
    """T-FX-PURGE-5: MODERN-only fault_ids stripped; in-scope fixtures don't
    surface modern-only families as top-1."""

    _STRIPPED_FAULT_IDS = frozenset({"ERR-E3-F501", "ERR-RM-005"})
    _MODERN_ONLY_FAULT_NAMES = frozenset({
        "gdi_hpfp_internal_seal_leak",
        "hpfp_seal_leak",
    })

    def test_stripped_fault_ids_absent_from_registry(self, registry_path):
        """ERR-E3-F501 and ERR-RM-005 must NOT be in global_fault_registry.json."""
        import json
        with open(registry_path) as f:
            data = json.load(f)
        live_ids = {r["fault_id"] for r in data["registry"]}
        for fid in self._STRIPPED_FAULT_IDS:
            assert fid not in live_ids, (
                f"{fid} found in registry — PURGE-2 should have stripped it"
            )

    def test_stripped_fault_ids_absent_from_live_router_registry(
        self, router_v2: FaultAtlasRouter
    ):
        """The live legacy router registry does not contain stripped rules."""
        live_ids = {r.fault_id for r in router_v2.registry}
        for fid in self._STRIPPED_FAULT_IDS:
            assert fid not in live_ids, (
                f"{fid} found in live router registry — PURGE-2 stripped it from JSON"
            )

    def test_modern_only_fault_names_absent_from_registry(self, registry_path):
        """MODERN-only fault names must NOT appear in any registry rule."""
        import json
        with open(registry_path) as f:
            data = json.load(f)
        live_names = {r.get("fault_name", "") for r in data["registry"]}
        for name in self._MODERN_ONLY_FAULT_NAMES:
            assert name not in live_names, (
                f"MODERN-only fault_name '{name}' found in registry"
            )


# ---------------------------------------------------------------------------
# No-start branch (T-COMV2-NOSTART-1)
# ---------------------------------------------------------------------------


# --- schema round-trip tests ---


def test_nostart_schema_roundtrip() -> None:
    """MONITOR_ABORTED parses and ff_fuel_spark_cut_at_crank round-trips."""
    # MONITOR_ABORTED parses on Mode06MonitorResult.state
    monitor = Mode06MonitorResult(
        monitor_id="MID_02_TID_0B",
        state=Mode06MonitorState.MONITOR_ABORTED,
        margin_pct=0.0,
        target_component="O2_SENSOR_B1S1",
    )
    assert monitor.state == Mode06MonitorState.MONITOR_ABORTED
    assert monitor.state.value == "MONITOR_ABORTED"

    # ff_fuel_spark_cut_at_crank round-trips through FreezeFrameRecord
    ff = FreezeFrameRecord(
        calculated_load_pct=0.0,
        engine_rpm=0,
        coolant_temp_c=85.0,
        short_term_ft1=0.0,
        long_term_ft1=0.0,
        manifold_pressure_kpa=100.0,
        vehicle_speed_kmh=0,
        ignition_advance_deg=10.0,
        intake_air_temp_c=20.0,
        maf_gps=0.0,
        throttle_pos_pct=0.0,
        fuel_system_status=FuelSystemStatus.OL,
        ff_fuel_spark_cut_at_crank=True,
    )
    dumped = ff.model_dump()
    assert dumped["ff_fuel_spark_cut_at_crank"] is True

    ff_default = FreezeFrameRecord(
        calculated_load_pct=0.0,
        engine_rpm=0,
        coolant_temp_c=85.0,
        short_term_ft1=0.0,
        long_term_ft1=0.0,
        manifold_pressure_kpa=100.0,
        vehicle_speed_kmh=0,
        ignition_advance_deg=10.0,
        intake_air_temp_c=20.0,
        maf_gps=0.0,
        throttle_pos_pct=0.0,
        fuel_system_status=FuelSystemStatus.OL,
    )
    assert ff_default.ff_fuel_spark_cut_at_crank is False
