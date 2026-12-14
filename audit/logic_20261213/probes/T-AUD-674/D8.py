"""Probe D8 (T-AUD-674): Absent coolant_temp_c treated as warmed engine by semantic checker and bucketing."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    p = str(ROOT / "labs/obdlab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from obdlab.core.analytics_preconditions import AnalyticsPreconditions
    from obdlab.core.semantic_consistency_checker import SemanticConsistencyChecker
    from obdlab.core.state_bucketing import compute_bucket
    from obdlab.schemas.vocabulary import RpmStateBucket, TrimAnalyticsGate

    pids = {"engine_rpm": 800, "calculated_engine_load_pct": 20.0}
    sem = SemanticConsistencyChecker().evaluate(pids, None)
    bucket = compute_bucket(pids, None)
    gate = AnalyticsPreconditions.evaluate(pids)
    if (
        sem["engine_warmed"] is True
        and bucket != RpmStateBucket.COLD_OPEN_LOOP_INVALID
        and gate == TrimAnalyticsGate.ENGINE_COLD
    ):
        print(
            f"REPRO D8 ect=None->(engine_warmed={sem['engine_warmed']},bucket={bucket.value}) "
            f"vs (False,COLD_OPEN_LOOP_INVALID) matching AnalyticsPreconditions={gate.value}"
        )
        return 0
    print("NOREPRO D8")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
