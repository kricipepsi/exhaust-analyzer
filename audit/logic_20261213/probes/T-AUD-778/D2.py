"""Probe D2: a confidence=NONE vehicle_dna decode still sends its displacement as a decoded value."""

from __future__ import annotations

import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.ingestion import OrchestratorInboundRequest  # noqa: E402


def request(confidence: str = "HIGH") -> OrchestratorInboundRequest:
    """A will_not_start request sent with vehicle_dna instead of metadata (SEMANTIC_CONTRACT §4.3)."""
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


def main() -> int:
    meta = request(confidence="NONE").metadata
    litres, cylinders = meta.engine_displacement_liters, meta.cylinder_count_decoded
    if litres is not None:
        print(
            f"REPRO D2 metadata.engine_displacement_liters={litres} at confidence NONE vs None "
            f"(cylinder_count_decoded={cylinders} beside it, ingestion.py:567; T-AUD-393 in composition.py::_build_metadata)"
        )
        return 0
    print("NOREPRO D2 metadata.engine_displacement_liters=None at confidence NONE")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
