"""T-AUD-841 (logic defect T-AUD-674 D8): an absent ECT is not a warm engine.

Before the fix coolant_temp_c=None gave engine_warmed=True and a running-state bucket, while
AnalyticsPreconditions already reported ENGINE_COLD for the same frame.
Tags: NEW fails on the base; PIN passes there and after.
"""

from __future__ import annotations

from obdlab.core.semantic_consistency_checker import SemanticConsistencyChecker
from obdlab.core.state_bucketing import compute_bucket
from obdlab.schemas.vocabulary import RpmStateBucket

_PIDS = {"engine_rpm": 800, "calculated_engine_load_pct": 20.0}


def test_absent_ect_is_not_warmed() -> None:
    """NEW: no coolant_temp_c gives engine_warmed False and the cold bucket."""
    assert SemanticConsistencyChecker().evaluate(dict(_PIDS), None)["engine_warmed"] is False
    assert compute_bucket(dict(_PIDS), None) == RpmStateBucket.COLD_OPEN_LOOP_INVALID


def test_warm_ect_still_buckets_idle() -> None:
    """PIN: a warm ECT keeps the running-state bucket."""
    pids = dict(_PIDS, coolant_temp_c=90.0)
    assert SemanticConsistencyChecker().evaluate(pids, None)["engine_warmed"] is True
    assert compute_bucket(pids, None) == RpmStateBucket.STABILIZED_IDLE
