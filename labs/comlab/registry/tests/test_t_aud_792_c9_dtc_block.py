"""T-AUD-792 (T-AUD-672 D1): a confirmed, pending or permanent DTC, or the MIL on, blocks C9 SYSTEM_HEALTH_CONFIRMED.

The OBD DTC counters can read 0 while DTCLab holds a code and the MIL is lit (probe D1, era3_014-like input).
Tags: NEW fails on the base 477a4501 (C9 read only the counters).
"""

from __future__ import annotations

from registry.integration_shim import HealthConfirmationState, _health_confirmation_state, _Observation

# Every C9 check healthy (probe D1 counters and trims are inside every threshold).
_HEALTHY = {
    "readiness_supported_complete_bool": 1.0, "stored_dtc_count": 0, "pending_dtc_count": 0,
    "permanent_dtc_count": 0, "mode06_min_margin_pct": 20.0,
    "warmup_cycles_since_clear": 13, "miles_since_clear": 1186.0,
    "stft_idle_pct": 0.0, "ltft_idle_pct": 0.0, "stft_2500_pct": 0.0, "ltft_2500_pct": 0.0,
}


def _state(**fields: object) -> HealthConfirmationState | None:
    return _health_confirmation_state(_Observation(obd_pids=dict(_HEALTHY), **fields))  # pyright: ignore[reportArgumentType]


def test_confirmed_dtc_abstains() -> None:
    """NEW: a confirmed DTC blocks C9."""
    assert _state(dtcs=["P0507"]) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_pending_dtc_abstains() -> None:
    """NEW: a pending DTC blocks C9."""
    assert _state(pending_dtcs=["P0507"]) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_permanent_dtc_abstains() -> None:
    """NEW: a permanent DTC blocks C9."""
    assert _state(permanent_dtcs=["P0507"]) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_active_mil_abstains() -> None:
    """NEW: the MIL on blocks C9."""
    assert _state(active_mil=True) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_no_dtc_mil_off_confirms() -> None:
    """PIN (mutant: block on every observation): no DTC and the MIL off still confirms."""
    assert _state(active_mil=False) == HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED
