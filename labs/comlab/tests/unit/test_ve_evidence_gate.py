"""VE-as-evidence circularity gate tests for T-COMV2-VE-GATE-1."""

from __future__ import annotations



from comlab.schemas.ingestion import OBDLiveDataPayload
from comlab.schemas.vocabulary import (
    EngineStateBucket,
    NodeMAFStatus,
    NodeMAPStatus,
    O2FailureMode,
    TrimAnalyticsGate,
    VEValidity,
)


def test_ve_pct_accepts_overshoot() -> None:
    """The COMLab mirror accepts the emitter's thermal-shock overshoot range."""
    payload = OBDLiveDataPayload(
        engine_warmed=True,
        total_trim_correction_delta=0.0,
        normalized_obd_lambda=1.0,
        ve_pct=150.0,
        ve_validity=VEValidity.VALID,
        rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
        trim_analytics_gate=TrimAnalyticsGate.VALID,
        o2_failure_mode=O2FailureMode.NO_FAULT,
        maf_status=NodeMAFStatus.REAL_SENSOR_FEED,
        map_status=NodeMAPStatus.REAL_SENSOR_FEED,
    )

    assert payload.ve_pct == 150.0
