"""T-AUD-79 (fix plan G5c, ruling T-AUD-78): v1 obd_live_pids trim gates of worn rings, retarded cam and oil poisoning.

ERR-MW-003 admits STFT in [-25, 10] (the 2500 rpm ring signature <= -12 %); ERR-CT-003 admits the rich trim of a
retarded cam, LTFT <= -10 %; ERR-CF-006 admits only a near-healthy LTFT in [-10, 10].
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter


@pytest.fixture(scope="module")
def rows(registry_path):
    router = FaultAtlasRouter(
        str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=False
    )
    # The v1 registry repeats some fault_ids with another gas state (ERR-CT-003 also under VVT_FAILURE): key by both.
    return {
        (r.fault_id, r.cross_domain_matrix.gas_lab_state): r for r in router.registry
    }


def _admits(row, pid: str, value: float) -> bool:
    c = row.cross_domain_matrix.obd_live_pids[pid]
    return FaultAtlasRouter.evaluate_operator(c.operator, value, c.value)


@pytest.mark.parametrize(
    ("fault_id", "pid", "value", "admitted"),
    [
        (
            "ERR-MW-003",
            "shrtft1",
            -15.0,
            True,
        ),  # rings at 2500 rpm, oil vapour trimmed out: was pruned at -10
        ("ERR-MW-003", "shrtft1", -26.0, False),
        ("ERR-MW-003", "shrtft1", 11.0, False),
        (
            "ERR-CT-003",
            "longft1",
            -20.0,
            True,
        ),  # retarded cam, rich: the old shrtft1 > 5 gate could never fire
        ("ERR-CT-003", "longft1", 6.0, False),
        ("ERR-CF-006", "longft1", -7.0, True),
        (
            "ERR-CF-006",
            "longft1",
            15.0,
            False,
        ),  # lean +15 %: a vacuum-leak sign, not oil poisoning
        ("ERR-CF-006", "longft1", -11.0, False),
    ],
)
def test_g5c_trim_gate(
    rows, fault_id: str, pid: str, value: float, admitted: bool
) -> None:
    state = {
        "ERR-MW-003": "WORN_PISTON_RINGS",
        "ERR-CT-003": "CAM_TIMING_RETARDED_MAP",
        "ERR-CF-006": "POA_SIGNATURE",
    }
    assert _admits(rows[(fault_id, state[fault_id])], pid, value) is admitted
