"""Probe D7 (T-AUD-674): VEEngine substitutes IAT=25.0 C when intake_air_temp_c is absent."""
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
        engine_displacement_liters=2.0,
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.NARROWBAND_0_TO_1V,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )
    ve_pct, _, _, validity = VEEngine().compute_ve(
        {"mass_airflow_gps": 3.24, "manifold_vacuum_kpa": 32.0, "engine_rpm": 800},
        RpmStateBucket.STABILIZED_IDLE,
        dna,
    )
    if ve_pct is not None and validity != VEValidity.UNKNOWN:
        print(
            f"REPRO D7 missing_iat->(ve_pct={ve_pct:.2f},validity={validity.value}) "
            "vs (None, VEValidity.UNKNOWN)"
        )
        return 0
    print("NOREPRO D7")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
