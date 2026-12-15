"""T-AUD-778 D1, D2, D3 (T-AUD-879): the `vehicle_dna` derivation mirrors `composition.py::_build_metadata`."""

import uuid
from datetime import datetime, timezone

from comlab.schemas.ingestion import DownstreamTrimRole, OrchestratorInboundRequest


def _request(confidence: str) -> OrchestratorInboundRequest:
    vin_dna = {
        "vin": "WVWZZZ1JZXW000001", "make": "VW", "model": "Golf", "model_year": 2008,
        "engine_displacement_liters": 2.0, "cylinder_count": 4, "number_of_banks": 1,
        "induction_type": "NATURALLY_ASPIRATED", "fuel_delivery_type": "GDI",
        "air_metering_architecture": {"has_maf_sensor": True, "has_map_sensor": True,
                                      "primary_load_calculation": "HYBRID_MAF_MAP"},
        "air_metering_strategy": "DUAL_MAF_MAP_CROSSCHECK",
        "emissions": {"upstream_o2_type": "NARROWBAND", "downstream_o2_present": True,
                      "downstream_trim_role": "SECONDARY_FUEL_TRIM", "egr_equipped": False, "has_catalyst": True},
        "euro_emission_category": "EURO_4", "stress_idle_rpm_target": 3000,
        "confidence": confidence, "resolved_horizon": "HORIZON_ADAPTIVE",
    }
    vehicle_dna = {"session_id": str(uuid.uuid4()), "timestamp": datetime.now(timezone.utc).isoformat(),
                   "schema_version": "1.0", "vin_dna": vin_dna}
    return OrchestratorInboundRequest.model_validate(
        {"vehicle_dna": vehicle_dna, "symptom_dna": {"environmental_conditions": {"engine_state": "will_not_start"}}}
    )


def test_none_confidence_request_mirrors_producer() -> None:
    req = _request("NONE")
    assert req.metadata.fuel_delivery_type is not None
    assert req.metadata.fuel_delivery_type.value == "GDI"
    assert req.metadata.engine_displacement_liters is None
    assert req.downstream_trim_role == DownstreamTrimRole.SECONDARY_FUEL_TRIM


def test_high_confidence_keeps_displacement() -> None:
    assert _request("HIGH").metadata.engine_displacement_liters == 2.0
