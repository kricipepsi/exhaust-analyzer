"""T-AUD-1000: OrchestratorInboundRequest.downstream_o2_present contract and router consumption."""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

import pytest
from pydantic import ValidationError

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import (
    AirMeteringArchitecture,
    EmissionsConfiguration,
    GasLabPayload,
    OrchestratorInboundRequest,
    SessionMetadata,
    VehicleDNA,
    VinDNA,
)
from comlab.schemas.vocabulary import (
    AirMeteringStrategy,
    DownstreamTrimRole,
    EuroEmissionCategory,
    FuelDeliveryType,
    Horizon,
    InductionType,
    PrimaryLoadCalculation,
    SampleValidity,
    UpstreamO2Type,
    VinConfidence,
)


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


def _vehicle_dna(*, downstream_o2_present: bool, has_catalyst: bool = True) -> VehicleDNA:
    return VehicleDNA(
        session_id=uuid4(),
        timestamp=datetime(2026, 12, 19, 0, 0, 0, tzinfo=timezone.utc),
        schema_version="1.0",
        vin_dna=VinDNA(
            vin="VF7SA5FR8AW511081",
            make="CITROEN",
            model="C3",
            model_year=2010,
            engine_displacement_liters=1.598,
            cylinder_count=4,
            number_of_banks=1,
            induction_type=InductionType.TURBOCHARGED,
            fuel_delivery_type=FuelDeliveryType.GDI,
            air_metering_architecture=AirMeteringArchitecture(
                has_maf_sensor=False,
                has_map_sensor=True,
                primary_load_calculation=PrimaryLoadCalculation.MAP_ONLY,
            ),
            air_metering_strategy=AirMeteringStrategy.MAP_ONLY_SPEED_DENSITY,
            emissions=EmissionsConfiguration(
                upstream_o2_type=UpstreamO2Type.NARROWBAND,
                downstream_o2_present=downstream_o2_present,
                downstream_trim_role=DownstreamTrimRole.NONE,
                egr_equipped=False,
                has_catalyst=has_catalyst,
            ),
            euro_emission_category=EuroEmissionCategory.EURO_5,
            stress_idle_rpm_target=3000,
            confidence=VinConfidence.HIGH,
            resolved_horizon=Horizon.MODERN,
        ),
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


@pytest.mark.parametrize("flag", [True, False])
def test_vehicle_dna_with_matching_downstream_o2_present_validates(flag: bool) -> None:
    req = OrchestratorInboundRequest.model_validate(
        {
            "vehicle_dna": _vehicle_dna(downstream_o2_present=flag),
            "gas_lab_output": _gas_payload(),
            "downstream_o2_present": flag,
        }
    )
    assert req.downstream_o2_present is flag


@pytest.mark.parametrize(("dna_flag", "req_flag"), [(True, False), (False, True)])
def test_vehicle_dna_conflicting_downstream_o2_present_raises_err_contract_002(
    dna_flag: bool,
    req_flag: bool,
) -> None:
    with pytest.raises(ValidationError, match="ERR-CONTRACT-002"):
        OrchestratorInboundRequest.model_validate(
            {
                "vehicle_dna": _vehicle_dna(downstream_o2_present=dna_flag),
                "gas_lab_output": _gas_payload(),
                "downstream_o2_present": req_flag,
            }
        )


def test_vehicle_dna_omitted_downstream_o2_present_falls_back_in_router() -> None:
    """When downstream_o2_present is omitted on a vehicle_dna request, router falls back to vehicle_dna."""
    req = OrchestratorInboundRequest.model_validate(
        {
            "vehicle_dna": _vehicle_dna(downstream_o2_present=True, has_catalyst=True),
            "gas_lab_output": _gas_payload(),
        }
    )
    assert req.downstream_o2_present is None
    res = LabPipelineAggregator().process(req)
    assert res.performance_analytics.catalyst_efficiency_index_pct == 20.4


def test_metadata_request_downstream_o2_present_reaches_router_catalyst_index() -> None:
    """Top-level downstream_o2_present controls catalyst_efficiency_index_pct when vehicle_dna is None."""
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
