"""T-AUD-1000: OrchestratorInboundRequest.downstream_o2_present contract and router consumption."""

from __future__ import annotations

from uuid import uuid4

import pytest

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import GasLabPayload, OrchestratorInboundRequest, SessionMetadata
from comlab.schemas.vocabulary import SampleValidity, VinConfidence


def _metadata() -> SessionMetadata:
    return SessionMetadata(
        session_id=uuid4(),
        vin_dna_string="VF7SA5FR8AW511081",
        resolved_horizon="HORIZON_MODERN",
        cylinder_count=4,
        schema_version="1.0",
        vin_confidence=VinConfidence.HIGH,
    )


def _gas_payload() -> GasLabPayload:
    # lambda_chem = 1.0022125458506295 -> lean branch -> CHI = round(0.30 * (250 - 80) / 250 * 100, 1) = 20.4
    return GasLabPayload(
        chemical_state="NORMAL_OPERATION",
        gas_co=0.3,
        gas_hc=80,
        gas_co2=14.8,
        gas_o2=0.3,
        gas_nox=50,
        lambda_chem=1.0022125458506295,
        sample_validity=SampleValidity.VALID,
    )


def test_legacy_payload_without_downstream_o2_present_is_valid_and_defaults_none() -> None:
    """An old payload omitting downstream_o2_present stays valid and defaults to None."""
    req = OrchestratorInboundRequest.model_validate(
        {
            "metadata": _metadata().model_dump(mode="json"),
            "gas_lab_output": _gas_payload().model_dump(mode="json"),
        }
    )
    assert req.downstream_o2_present is None


@pytest.mark.parametrize("flag", [True, False])
def test_explicit_downstream_o2_present_validates_on_metadata_shape(flag: bool) -> None:
    req = OrchestratorInboundRequest(
        metadata=_metadata(),
        gas_lab_output=_gas_payload(),
        downstream_o2_present=flag,
    )
    assert req.downstream_o2_present is flag


def test_metadata_request_downstream_o2_present_reaches_router_catalyst_index() -> None:
    """Top-level downstream_o2_present controls catalyst_efficiency_index_pct."""
    agg = LabPipelineAggregator()
    res_true = agg.process(
        OrchestratorInboundRequest(
            metadata=_metadata(),
            gas_lab_output=_gas_payload(),
            has_catalyst=True,
            downstream_o2_present=True,
        )
    )
    res_false = agg.process(
        OrchestratorInboundRequest(
            metadata=_metadata(),
            gas_lab_output=_gas_payload(),
            has_catalyst=True,
            downstream_o2_present=False,
        )
    )
    res_none = agg.process(
        OrchestratorInboundRequest(
            metadata=_metadata(),
            gas_lab_output=_gas_payload(),
            has_catalyst=True,
        )
    )
    assert res_true.performance_analytics.catalyst_efficiency_index_pct == 20.4
    assert res_false.performance_analytics.catalyst_efficiency_index_pct is None
    assert res_none.performance_analytics.catalyst_efficiency_index_pct is None
