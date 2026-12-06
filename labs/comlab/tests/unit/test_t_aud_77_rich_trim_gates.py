"""T-AUD-77 (fix plan G5b, ruling T-AUD-76): the v1 obd_live_pids LTFT gates of three rich faults.

ERR-RM-004 and ERR-RM-003 admit at the sourced rich bound LTFT <= -10 %; ERR-RM-007 (FPR diaphragm rupture) admits
only trims pegged at the floor, LTFT <= -23 %.
"""

from __future__ import annotations

import pytest

from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter


@pytest.fixture(scope="module")
def rows(registry_path):
    router = FaultAtlasRouter(
        str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=False
    )
    return {r.fault_id: r for r in router.registry}


def _admits(row, ltft: float) -> bool:
    c = row.cross_domain_matrix.obd_live_pids["longft1"]
    return FaultAtlasRouter.evaluate_operator(c.operator, ltft, c.value)


@pytest.mark.parametrize(
    ("fault_id", "ltft", "admitted"),
    [
        ("ERR-RM-004", -11.0, True),  # purge stuck open, LTFT -11 %: was pruned at -12
        ("ERR-RM-004", -9.0, False),
        (
            "ERR-RM-003",
            -13.0,
            True,
        ),  # small injector drip, LTFT -13 %: was pruned at -15
        ("ERR-RM-003", -9.0, False),
        (
            "ERR-RM-007",
            -21.0,
            False,
        ),  # leaking injector at -21 %: no longer an FPR rupture
        ("ERR-RM-007", -23.0, True),
        ("ERR-RM-007", -25.0, True),  # DTCLab FPR cases (TW0492, TW0493)
    ],
)
def test_rich_trim_gate(rows, fault_id: str, ltft: float, admitted: bool) -> None:
    assert _admits(rows[fault_id], ltft) is admitted
