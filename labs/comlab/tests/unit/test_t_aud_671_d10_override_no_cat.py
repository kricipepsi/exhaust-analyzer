"""T-AUD-823 (T-AUD-671 D10): the catalyst-damage override changes nothing on a vehicle with no catalyst.

Wiki 02_lab_input_contract.md: `has_catalyst` is the catalyst-damage override gate.
Mutant: drop the has_catalyst guard; test_no_catalyst_severity_not_overridden fails.
"""

from __future__ import annotations

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_router import FaultAtlasRouter
from comlab.schemas.response import PerformanceAnalytics
from tests.unit.test_fault_atlas_router import _make_request


def _override(has_catalyst: bool) -> PerformanceAnalytics:
    req = _make_request(
        chemical_state="IGNITION_MISFIRE",
        confirmed_dtcs=["P0301"],
        active_mil=True,
        mil_flashing=True,
    ).model_copy(update={"has_catalyst": has_catalyst})
    analytics = PerformanceAnalytics(
        kinetic_power_loss_pct=15.0,
        catalyst_efficiency_index_pct=90.0,
        lambda_perception_delta=0.0,
        o2_sensor_bias_verdict=None,
        severity_level="WARNING_DEGRADED_PERFORMANCE",
    )
    return FaultAtlasRouter(PowerLossAnalytics()).apply_catalyst_damage_override(req, analytics)


def test_no_catalyst_severity_not_overridden():
    assert _override(has_catalyst=False).severity_level == "WARNING_DEGRADED_PERFORMANCE"


def test_with_catalyst_forces_critical_stop():
    assert _override(has_catalyst=True).severity_level == "CRITICAL_IMMEDIATE_STOP"
