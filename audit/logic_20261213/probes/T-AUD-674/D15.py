"""Probe D15 (T-AUD-674): Dead/dropped internal outputs (trim_analytics_suspect, _o2_mode, SEMANTIC_ERROR)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab import OBDLivePayload, SensorSignalTranslator  # noqa: E402
from obdlab.core.exceptions import SemanticConsistencyError  # noqa: E402
from obdlab.core.semantic_consistency_checker import SemanticConsistencyChecker  # noqa: E402
from obdlab.schemas.vocabulary import FuelSystemStatus, TrimAnalyticsGate  # noqa: E402


def main() -> int:
    # 1. SemanticConsistencyChecker computes trim_analytics_suspect=True on warm OL_FAULT,
    #    but SensorSignalTranslator drops it and OBDLivePayload carries no field for it.
    pids_ol_fault = {
        "engine_rpm": 800,
        "coolant_temp_c": 90.0,
        "shrtft1": 2.0,
        "longft1": 1.0,
        "pid_oxygen_sensor_volts": 0.45,
        "fuel_system_status": FuelSystemStatus.OL_FAULT,
    }
    sem = SemanticConsistencyChecker().evaluate(pids_ol_fault, None)
    suspect_dropped = (
        sem.get("trim_analytics_suspect") is True
        and "trim_analytics_suspect" not in OBDLivePayload.model_fields
    )

    # 2. Physics Gate failure raises SemanticConsistencyError rather than returning
    #    a payload with TrimAnalyticsGate.SEMANTIC_ERROR.
    semantic_error_unreachable = False
    try:
        out = SensorSignalTranslator().translate(
            {**pids_ol_fault, "fuel_system_status": FuelSystemStatus.OL}
        )
        semantic_error_unreachable = out.trim_analytics_gate != TrimAnalyticsGate.SEMANTIC_ERROR
    except SemanticConsistencyError:
        semantic_error_unreachable = True

    if suspect_dropped and semantic_error_unreachable:
        print(
            "REPRO D15 trim_analytics_suspect=True dropped_from_payload, "
            "Physics_Gate_2 raises SemanticConsistencyError (SEMANTIC_ERROR unreachable) "
            "vs wiki §4.2 propagation / live gate path"
        )
        return 0
    print("NOREPRO D15")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
