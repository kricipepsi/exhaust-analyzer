"""T-AUD-862 (T-AUD-774 D2): DeltaEngine handles a will_not_start request with no low-frame gas reading."""

from __future__ import annotations

from uuid import uuid4

from comlab.analytics.delta_engine import DeltaEngine
from comlab.schemas.ingestion import OrchestratorInboundRequest, SecondOperatingPointFrame, SessionMetadata
from comlab.schemas.vocabulary import EngineStateBucket, VinConfidence


def _request(bucket: EngineStateBucket) -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=None,
        symptom_dna={"environmental_conditions": {"engine_state": "will_not_start"}},
        second_operating_point=SecondOperatingPointFrame(
            rpm_state_bucket=bucket, engine_rpm=1200, shrtft1=2.0, longft1=3.0
        ),
    )


def test_no_gas_gives_zero_confidence_signature() -> None:
    sig = DeltaEngine.compute_delta_signature(_request(EngineStateBucket.STRESS_IDLE))
    assert sig.confidence == 0.0


def test_no_gas_gas_delta_abstains_in_gas_band() -> None:
    req = _request(DeltaEngine._GAS_BAND)
    assert DeltaEngine._delta_gas(req, req.second_operating_point).gas_profile == "ABSTAIN"
