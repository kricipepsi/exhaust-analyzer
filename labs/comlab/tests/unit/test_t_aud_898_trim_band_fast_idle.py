"""Unit tests for T-AUD-898: ΔTrim band aligned to fast idle (REGULATORY_HIGH_IDLE).

Verifies that a single ~2500 rpm fast-idle second operating point evaluates both
ΔTrim and Δgas (no ABSTAIN on either), while STRESS_IDLE abstains on ΔTrim.
"""

from __future__ import annotations

from uuid import uuid4

from comlab.analytics.delta_engine import DeltaEngine
from comlab.schemas.ingestion import (
    GasLabPayload,
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
    SecondOperatingPointFrame,
    SessionMetadata,
)
from comlab.schemas.vocabulary import (
    AirMeteringStrategy,
    EngineStateBucket,
    InductionType,
    SampleValidity,
    TrimAnalyticsGate,
    VinConfidence,
)


def _d5_request(bucket: EngineStateBucket) -> OrchestratorInboundRequest:
    """Build the T-AUD-774/D5 request with *bucket* on the second operating point."""
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state="NORMAL_OPERATION",
            gas_co=0.30,
            gas_hc=120,  # wiki: delta-relations/07 — worn valve seals low idle HC
            gas_co2=14.2,
            gas_o2=0.50,
            gas_nox=0,
            lambda_chem=1.003,
            sample_validity=SampleValidity.VALID,
        ),
        obd_live_data=OBDLiveDataPayload(
            engine_warmed=True,
            total_trim_correction_delta=20.0,  # wiki: delta-relations/02 — vacuum leak low idle +15..+25
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
        ),
        second_operating_point=SecondOperatingPointFrame(
            rpm_state_bucket=bucket,
            engine_rpm=2500,  # T-AUD-898 (answer 30, 898-Q01): fast idle ~2500 rpm
            total_trim_correction_delta=2.0,  # wiki: delta-relations/02 — ΔTrim -18 % (vacuum leak)
            gas_hc=15,  # wiki: delta-relations/07 — ΔHC -105 ppm (worn valve seals)
            gas_co=0.10,
            gas_co2=14.8,
            gas_o2=0.30,
            gas_nox=0,
            lambda_chem=1.014,
            air_metering_strategy=AirMeteringStrategy.MAF_ONLY,
            induction_type=InductionType.NATURALLY_ASPIRATED,
        ),
    )


def test_fast_idle_evaluates_both_trim_and_gas_profiles() -> None:
    """R4(a) decisive: REGULATORY_HIGH_IDLE yields non-ABSTAIN ΔTrim and Δgas."""
    sig = DeltaEngine.compute_delta_signature(
        _d5_request(EngineStateBucket.REGULATORY_HIGH_IDLE)
    )
    assert sig.trim.profile != "ABSTAIN"
    assert sig.gas.gas_profile != "ABSTAIN"
    assert sig.trim.profile == "VACUUM_LEAK"
    assert sig.gas.gas_profile == "WORN_VALVE_SEALS"


def test_stress_idle_abstains_on_trim_profile() -> None:
    """R4(b) guard: STRESS_IDLE abstains on ΔTrim after aligning _TRIM_BAND to fast idle."""
    sig = DeltaEngine.compute_delta_signature(
        _d5_request(EngineStateBucket.STRESS_IDLE)
    )
    assert sig.trim.profile == "ABSTAIN"
