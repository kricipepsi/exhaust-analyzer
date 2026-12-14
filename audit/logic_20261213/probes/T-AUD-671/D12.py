"""Probe D12: HorizonContextInjector.from_vehicle_dna returns mutable shared cache and omits MODERN mask."""

from __future__ import annotations

import logging
import sys
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from comlab.core.horizon_context_injector import HorizonContextInjector  # noqa: E402
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator  # noqa: E402
from comlab.schemas.ingestion import VehicleDNA  # noqa: E402


def main() -> int:
    masks_path = ROOT / "labs/comlab/comlab/config/eras_sensitivity_masks.yaml"
    inj = HorizonContextInjector(masks_path)
    vd_modern = VehicleDNA.model_validate(
        {
            "session_id": str(uuid4()),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "schema_version": "1.0",
            "vin_dna": {
                "vin": "WVWZZZ1JZ3W000001",
                "make": "VW",
                "model": "Golf",
                "model_year": 2015,
                "engine_displacement_liters": 2.0,
                "cylinder_count": 4,
                "number_of_banks": 1,
                "induction_type": "NATURALLY_ASPIRATED",
                "fuel_delivery_type": "GDI",
                "air_metering_architecture": {
                    "has_maf_sensor": True,
                    "has_map_sensor": False,
                    "primary_load_calculation": "MAF_ONLY",
                },
                "air_metering_strategy": "MAF_ONLY",
                "emissions": {
                    "upstream_o2_type": "WIDEBAND_LAMBDA",
                    "downstream_o2_present": True,
                    "egr_equipped": False,
                },
                "euro_emission_category": "EURO_6",
                "stress_idle_rpm_target": 3000,
                "confidence": "HIGH",
                "resolved_horizon": "HORIZON_MODERN",
            },
        }
    )

    ctx1 = inj.from_vehicle_dna(vd_modern)
    modern_empty = ctx1.threshold_mask == {}
    ctx1.threshold_mask["__probe_mutation__"] = True
    ctx2 = inj.from_vehicle_dna(vd_modern)
    aliased = "__probe_mutation__" in ctx2.threshold_mask
    agg_tol = LabPipelineAggregator()._lambda_tolerance_for_horizon(ctx2.resolved_horizon)

    if aliased or (modern_empty and agg_tol == 0.02):
        print(
            f"REPRO D12 aliased={aliased}, modern_mask_empty={modern_empty}, "
            f"aggregator_modern_lambda_tol={agg_tol} "
            "vs isolated copy and consistent HORIZON_MODERN mask"
        )
        return 0
    print(f"NOREPRO D12 aliased={aliased}, modern_mask_empty={modern_empty}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
