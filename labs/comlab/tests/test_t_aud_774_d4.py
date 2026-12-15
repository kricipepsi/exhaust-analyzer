"""T-AUD-774 D4 (T-AUD-897): an untrusted operating-point pair is labelled `SINGLE_POINT`, not `FULL_FUSION`."""

from uuid import uuid4

from comlab.analytics.delta_engine import DeltaEngine, DeltaSignature
from comlab.schemas.ingestion import (
    GasLabPayload,
    OrchestratorInboundRequest,
    SecondOperatingPointFrame,
    SessionMetadata,
)
from comlab.schemas.vocabulary import EngineStateBucket, SampleValidity, VinConfidence


def _signature(rpm_stable: bool) -> DeltaSignature:
    request = OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state="NORMAL_OPERATION",
            gas_co=0.1, gas_hc=50, gas_co2=14.5, gas_o2=0.3, gas_nox=10,
            lambda_chem=1.0, sample_validity=SampleValidity.VALID,
        ),
        second_operating_point=SecondOperatingPointFrame(
            rpm_state_bucket=EngineStateBucket.REGULATORY_HIGH_IDLE,
            engine_rpm=2500,
            gas_hc=50, gas_co=0.1, gas_co2=14.5, gas_o2=0.3, gas_nox=10, lambda_chem=1.0,
            rpm_stable=rpm_stable,  # wiki: delta-relations/08 - unsettled RPM makes the pair untrusted
        ),
    )
    return DeltaEngine.compute_delta_signature(request)


def test_untrusted_pair_is_single_point() -> None:
    sig = _signature(rpm_stable=False)
    assert not sig.validity.trusted
    assert sig.degradation_mode == "SINGLE_POINT"


def test_untrusted_pair_stays_inert() -> None:
    sig = _signature(rpm_stable=False)
    assert sig.present
    assert sig.primary_profile == "UNTRUSTED"
    assert sig.confidence == 0.0
