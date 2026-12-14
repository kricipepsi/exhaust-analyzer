"""Probe D5 (T-AUD-674): VEEngine._classify_validity ignores bucket and dna_view parameters."""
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
    ve = VEEngine()
    ve_collapse, _, _, val_collapse = ve.compute_ve(
        {
            "mass_airflow_gps": 2.0,
            "manifold_vacuum_kpa": 55.0,
            "engine_rpm": 800,
            "intake_air_temp_c": 25.0,
        },
        RpmStateBucket.STABILIZED_IDLE,
        dna,
    )
    ve_skew, _, _, val_skew = ve.compute_ve(
        {
            "mass_airflow_gps": 6.0,
            "manifold_vacuum_kpa": 30.0,
            "engine_rpm": 800,
            "intake_air_temp_c": 25.0,
        },
        RpmStateBucket.STABILIZED_IDLE,
        dna,
    )
    if val_collapse == VEValidity.VALID or val_skew == VEValidity.VALID:
        print(
            f"REPRO D5 collapse(ve={ve_collapse:.1f}%)={val_collapse.value},"
            f"skew(ve={ve_skew:.1f}%)={val_skew.value} "
            "vs FAULT_VE_IDLE_COLLAPSE/FAULT_VE_SENSOR_SKEW"
        )
        return 0
    print("NOREPRO D5")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
