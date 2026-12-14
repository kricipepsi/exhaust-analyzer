"""Probe D6 (T-AUD-674): VEEngine crashes with ZeroDivisionError when displacement == 0.0."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    p = str(ROOT / "labs/obdlab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from obdlab.core.ve_engine import VEEngine
    from obdlab.schemas.dna_view import (
        AirMeteringStrategy,
        InductionType,
        O2SensorType,
        ObdLabDnaView,
        VinConfidence,
    )
    from obdlab.schemas.vocabulary import RpmStateBucket, VEValidity

    dna = ObdLabDnaView(
        engine_displacement_liters=0.0,
        air_metering_strategy=AirMeteringStrategy.MAF_ONLY,
        upstream_o2_type=O2SensorType.NARROWBAND_0_TO_1V,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )
    try:
        ve_pct, _, _, validity = VEEngine().compute_ve(
            {"mass_airflow_gps": 3.0, "engine_rpm": 800, "intake_air_temp_c": 25.0},
            RpmStateBucket.STABILIZED_IDLE,
            dna,
        )
    except ZeroDivisionError:
        print("REPRO D6 ZeroDivisionError on displacement=0.0 vs (None, ..., VEValidity.UNKNOWN)")
        return 0
    if ve_pct is None and validity == VEValidity.UNKNOWN:
        print("NOREPRO D6")
        return 1
    print(f"REPRO D6 ve_pct={ve_pct},validity={validity.value} vs (None, VEValidity.UNKNOWN)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
