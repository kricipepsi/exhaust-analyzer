"""T-AUD-83 (fix plan G7, sourcing T-AUD-82): v1 map_kpa gates of a worn engine and wrong valve timing.

Both faults lower idle vacuum, so MAP rises above the normal 27-40 kPa (18-22 inHg at sea level, MOTOR): the gates
admit map_kpa > 40 and prune a normal-vacuum reading.
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter

STATE = {"ERR-MW-005": "INCOMPLETE_COMBUSTION", "ERR-CT-001": "CAM_TIMING_RETARDED_MAP"}


@pytest.fixture(scope="module")
def rows(registry_path):
    router = FaultAtlasRouter(
        str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=False
    )
    return {
        (r.fault_id, r.cross_domain_matrix.gas_lab_state): r for r in router.registry
    }


@pytest.mark.parametrize(
    ("fault_id", "map_kpa", "admitted"),
    [
        (
            "ERR-MW-005",
            55.0,
            True,
        ),  # 13.5 inHg, steady low vacuum: was pruned by map_kpa < 30
        ("ERR-MW-005", 28.0, False),  # 21.6 inHg, normal vacuum
        (
            "ERR-CT-001",
            60.0,
            True,
        ),  # 12 inHg, inside OnAllCylinders' 8-14 inHg for wrong valve timing
        ("ERR-CT-001", 35.0, False),
    ],
)
def test_g7_map_gate(rows, fault_id: str, map_kpa: float, admitted: bool) -> None:
    c = rows[(fault_id, STATE[fault_id])].cross_domain_matrix.obd_live_pids["map_kpa"]
    assert FaultAtlasRouter.evaluate_operator(c.operator, map_kpa, c.value) is admitted
