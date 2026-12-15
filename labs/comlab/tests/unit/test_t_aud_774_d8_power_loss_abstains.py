"""T-AUD-865 (T-AUD-774 D8): PowerLossAnalytics.compute abstains on a will_not_start request with no gas reading."""

from __future__ import annotations

from uuid import uuid4

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.schemas.ingestion import OrchestratorInboundRequest, SessionMetadata
from comlab.schemas.vocabulary import VinConfidence


def test_will_not_start_without_gas_abstains() -> None:
    request = OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=None,
        symptom_dna={"environmental_conditions": {"engine_state": "will_not_start"}},
    )
    out = PowerLossAnalytics().compute(request, cylinder_count=4, lambda_perception_delta=0.12)
    assert out.kinetic_power_loss_pct is None
    assert out.catalyst_efficiency_index_pct is None
    assert out.severity_level == "NOT_ASSESSED"
    assert out.lambda_perception_delta == 0.12
