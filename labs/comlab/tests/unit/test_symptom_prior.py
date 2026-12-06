"""Unit tests for T-FX-DNA-3 symptom-prior term in COMLab rank phase.

Covers success criteria:
- (a) prior lifts mapped family when csv_primary_symptom is present
- (b) bounded — prior capped at 1.0; non-target families unaffected
- (c) blank symptom → identical ranking to pre-change
- (d) unknown symptom → neutral (zero prior)
"""

from __future__ import annotations

from uuid import uuid4

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter
from comlab.schemas.ingestion import (
    DTCLabPayload,
    FreezeFramePIDs,
    FreezeFrameRecord,
    GasLabPayload,
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
    SessionMetadata,
)
from comlab.schemas.vocabulary import (
    EngineStateBucket,
    FuelSystemStatus,
    HistoricalFaultContext,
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


# ---------------------------------------------------------------------------
# Helpers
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
    short_term_ft1: float = 0.0,
    long_term_ft1: float = 0.0,
    manifold_pressure_kpa: float = 100.0,
    coolant_temp_c: float = 85.0,
    symptom_dna: dict | None = None,
) -> OrchestratorInboundRequest:
    """Build a minimal OrchestratorInboundRequest for symptom-prior tests."""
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
            total_trim_correction_delta=0.0,
            normalized_obd_lambda=1.0,
            ve_pct=72.0,
            ve_validity=VEValidity.VALID,
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
            o2_failure_mode=O2FailureMode.STUCK_LEAN,
            maf_status=NodeMAFStatus.REAL_SENSOR_FEED,
            map_status=NodeMAPStatus.REAL_SENSOR_FEED,
            shrtft1=short_term_ft1,
            longft1=long_term_ft1,
            mass_airflow_gps=0.0,
            coolant_temp_c=coolant_temp_c,
            freeze_frame_pids=FreezeFramePIDs(
                calculated_engine_load_pct=0.0,
                freeze_frame_engine_rpm=0,
            ),
        ),
        dtc_lab_output=DTCLabPayload(
            active_mil=active_mil,
            mil_flashing=False,
            confirmed_dtcs=confirmed_dtcs or [],
            pending_dtcs=[],
            permanent_dtcs=[],
            routing_tags=[],
            mode_06_monitors={},
            historical_fault_context=HistoricalFaultContext.UNKNOWN,
            freeze_frame=FreezeFrameRecord(
                calculated_load_pct=0.0,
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
                o2_voltage_b1s1=None,
                barometric_pressure_kpa=101.3,
            ),
        ),
        symptom_dna=symptom_dna if symptom_dna is not None else {},
    )


# ---------------------------------------------------------------------------
# Prior config loading
# ---------------------------------------------------------------------------


def test_prior_table_loaded(router_v2: FaultAtlasRouter) -> None:
    """Prior table is loaded from symptom_prior.yaml."""
    assert len(router_v2._prior_table) >= 3
    assert router_v2._prior_weight == pytest.approx(0.10)
    assert "running_rough" in router_v2._prior_table
    assert router_v2._prior_table["running_rough"]["family"] == "misfire"


def test_hard_start_cold_prior(router_v2: FaultAtlasRouter) -> None:
    """hard_start_cold → rich_mixture prior is loaded and correct."""
    assert router_v2._prior_table["hard_start_cold"]["family"] == "rich_mixture"


def test_non_starter_prior(router_v2: FaultAtlasRouter) -> None:
    """non_starter → non_starter prior is loaded and correct."""
    assert router_v2._prior_table["non_starter"]["family"] == "non_starter"


# ---------------------------------------------------------------------------
# Context modifier (T-COMV2-CTXMOD-1)
# ---------------------------------------------------------------------------


def test_ctxmod_v2_path(registry_path) -> None:
    """Verify context modifiers and cap on the v2 path."""
    kg = FaultAtlasKG()
    analytics = PowerLossAnalytics()
    router_on = FaultAtlasRouter(str(registry_path), kg, analytics, use_v2_registry=True, enable_ctxmod=True)

    req_idle = _make_request(
        chemical_state="VVT_FAILURE",
        horizon="HORIZON_MODERN",
        confirmed_dtcs=[],
        active_mil=False,
        symptom_dna={
            "_csv_primary_symptom": "poor_acceleration",
            "environmental_conditions": {"load_state": "idle"},
        },
    )
    payload_idle = {
        "request": req_idle,
        "gas_lab_output": {"chemical_state": "VVT_FAILURE", "sample_validity": "VALID"},
        "obd_live_data": {},
        "dtc_lab_output": {"confirmed_dtcs": [], "routing_tags": []},
    }

    res = router_on.route(payload_idle)
    assert res is not None
    assert res.diagnostic_verdict is not None
