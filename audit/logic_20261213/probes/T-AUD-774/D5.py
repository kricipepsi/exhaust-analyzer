"""Probe D5: no single second frame yields both a ΔTrim and a Δgas profile, so Δgas never corroborates ΔTrim."""

from __future__ import annotations

import sys
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.delta_engine import DeltaEngine  # noqa: E402
from comlab.schemas.ingestion import (  # noqa: E402
    GasLabPayload,
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
    SecondOperatingPointFrame,
    SessionMetadata,
)
from comlab.schemas.vocabulary import (  # noqa: E402
    AirMeteringStrategy,
    EngineStateBucket,
    InductionType,
    NodeMAFStatus,
    NodeMAPStatus,
    O2FailureMode,
    SampleValidity,
    TrimAnalyticsGate,
    VEValidity,
    VinConfidence,
)


def _request(bucket: EngineStateBucket) -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state="NORMAL_OPERATION",
            gas_co=0.30, gas_hc=120, gas_co2=14.2, gas_o2=0.50, gas_nox=0,
            lambda_chem=1.003, sample_validity=SampleValidity.VALID,
        ),
        obd_live_data=OBDLiveDataPayload(
            engine_warmed=True,
            total_trim_correction_delta=20.0,
            ve_pct=72.0,
            ve_validity=VEValidity.VALID,
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
            o2_failure_mode=O2FailureMode.NO_FAULT,
            maf_status=NodeMAFStatus.REAL_SENSOR_FEED,
            map_status=NodeMAPStatus.REAL_SENSOR_FEED,
        ),
        second_operating_point=SecondOperatingPointFrame(
            rpm_state_bucket=bucket,
            engine_rpm=2500,
            total_trim_correction_delta=2.0,  # ΔTrim -18 from a +20 idle: vacuum-leak shape (delta-relations/02)
            gas_hc=15, gas_co=0.10, gas_co2=14.8, gas_o2=0.30, gas_nox=0,
            lambda_chem=1.014,  # ΔHC -105: worn-valve-seal shape (delta-relations/07)
            air_metering_strategy=AirMeteringStrategy.MAF_ONLY,
            induction_type=InductionType.NATURALLY_ASPIRATED,
        ),
    )


def main() -> int:
    both: list[str] = []
    for bucket in EngineStateBucket:
        sig = DeltaEngine.compute_delta_signature(_request(bucket))
        if sig.trim.profile != "ABSTAIN" and sig.gas.gas_profile != "ABSTAIN":
            both.append(str(bucket.value))
    if not both:
        print(
            f"REPRO D5 buckets with both ΔTrim and Δgas evaluated=0 of {len(EngineStateBucket)} vs >=1 "
            "(delta_engine.py:561 'Δgas corroborates'; delta-relations/07 routing note fuses Δgas + ΔTrim)"
        )
        return 0
    print(f"NOREPRO D5 both evaluated on {both}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
