"""T-AUD-922 (logic defect T-AUD-671 D11 R2): no computed power loss is ``None``, never a fabricated ``0.0``.

The gas-present value (19.4 %) is pinned by ``test_t_aud_671_d11_stage_d.py``.
"""

from __future__ import annotations

from uuid import uuid4

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest, SessionMetadata
from comlab.schemas.vocabulary import VinConfidence
from tests.fixtures import mock_gas_lab


def _metadata() -> SessionMetadata:
    return SessionMetadata(
        session_id=uuid4(),
        vin_dna_string="1FA6P8CF0HXXXXXXX",
        resolved_horizon="HORIZON_MODERN",
        cylinder_count=4,
        vin_confidence=VinConfidence.HIGH,
    )


def test_will_not_start_without_gas_has_no_power_loss() -> None:
    """Kills: the shim's base performance_analytics keeps the fixed 0.0 when Stage D does not run."""
    request = OrchestratorInboundRequest(  # built as probe T-AUD-774/D8
        metadata=_metadata(),
        gas_lab_output=None,  # admitted by _gas_required_unless_non_starter (CHARTER B4)
        symptom_dna={"environmental_conditions": {"engine_state": "will_not_start"}},
    )
    result = LabPipelineAggregator().process(request)
    assert result.performance_analytics.kinetic_power_loss_pct is None


def test_fatal_abort_has_no_power_loss() -> None:
    """Kills: the fatal-abort PerformanceAnalytics keeps the fixed 0.0."""
    request = OrchestratorInboundRequest(
        metadata=_metadata(),
        gas_lab_output=mock_gas_lab.sample_invalid(),  # ERR-ABORT-001
    )
    result = LabPipelineAggregator(enable_fatal_gates=True).process(request)
    assert result.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert result.performance_analytics.kinetic_power_loss_pct is None
