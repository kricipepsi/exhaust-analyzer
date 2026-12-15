"""Probe D4 (T-AUD-674): O2Normalizer._wideband_passthrough ignores canonical fuel_system_status."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    p = str(ROOT / "labs/obdlab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from obdlab.core.o2_normalizer import O2Normalizer
    from obdlab.schemas.dna_view import (
        AirMeteringStrategy,
        InductionType,
        O2SensorType,
        ObdLabDnaView,
        VinConfidence,
    )
    from obdlab.schemas.vocabulary import FuelSystemStatus, O2FailureMode

    dna = ObdLabDnaView(
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.WIDEBAND_LINEAR,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )
    normalizer = O2Normalizer()
    _, _, fail_canon = normalizer.normalize(
        {
            "pid_wideband_equivalence_ratio": 1.15,
            "coolant_temp_c": 90.0,
            "fuel_system_status": FuelSystemStatus.CL,
        },
        dna,
    )
    _, _, fail_legacy = normalizer.normalize(
        {
            "pid_wideband_equivalence_ratio": 1.15,
            "coolant_temp_c": 90.0,
            "fuel_sys_status": FuelSystemStatus.CL,
        },
        dna,
    )
    if (
        fail_canon == O2FailureMode.NO_FAULT
        and fail_legacy == O2FailureMode.WIDEBAND_OFFSET_CANDIDATE
    ):
        print(
            f"REPRO D4 fuel_system_status->{fail_canon.value} "
            f"vs {fail_legacy.value} (canonical key ignored)"
        )
        return 0
    print("NOREPRO D4")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
