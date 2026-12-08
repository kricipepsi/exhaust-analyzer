"""T-AUD-266 (RULING_T-AUD-265): the C9 gate skips the reset-age counters only for a car that lacks PIDs $30/$31.

The flag ``clear_counters_unsupported_bool`` treats the counters as passed only when both are absent; entered
counters always win, and every other C9 check (readiness, DTC counts, Mode $06 margin, trims) still binds.
Tags: NEW fails on the base fix/T-AUD-265 (the flag had no reader).
"""

from __future__ import annotations

from registry.integration_shim import _PID_DISPATCH, HealthConfirmationState, _health_confirmation_state, _Observation

# Every C9 check healthy, with no PID $30/$31 counters.
_HEALTHY_NO_COUNTERS = {
    "readiness_supported_complete_bool": 1.0, "stored_dtc_count": 0, "pending_dtc_count": 0,
    "permanent_dtc_count": 0, "mode06_min_margin_pct": 20.0,
    "stft_idle_pct": 0.0, "ltft_idle_pct": 0.0, "stft_2500_pct": 0.0, "ltft_2500_pct": 0.0,
}
_FLAG = {"clear_counters_unsupported_bool": 1.0}


def _state(pids: dict) -> HealthConfirmationState | None:
    return _health_confirmation_state(_Observation(obd_pids=dict(pids)))


def test_flag_without_counters_confirms() -> None:
    """NEW: flag + no counters + every other check healthy -> SYSTEM_HEALTH_CONFIRMED."""
    assert _state(_HEALTHY_NO_COUNTERS | _FLAG) == HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED


def test_no_flag_without_counters_abstains() -> None:
    """PIN (mutant: skip the counters without the flag): an unread counter still abstains."""
    assert _state(_HEALTHY_NO_COUNTERS) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_entered_counters_win_over_flag() -> None:
    """NEW (mutant: the flag overrides entered counters): 2 warm-ups and 50 miles abstain even with the flag."""
    pids = _HEALTHY_NO_COUNTERS | _FLAG | {"warmup_cycles_since_clear": 2, "miles_since_clear": 50.0}
    assert _state(pids) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_flag_does_not_bypass_readiness() -> None:
    """NEW (mutant: the flag bypasses readiness): readiness False abstains with the flag and no counters."""
    pids = _HEALTHY_NO_COUNTERS | _FLAG | {"readiness_supported_complete_bool": 0.0}
    assert _state(pids) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_flag_with_one_counter_abstains() -> None:
    """NEW (correction 1; mutant: skip when either counter is empty): one entered counter needs the other."""
    pids = _HEALTHY_NO_COUNTERS | _FLAG | {"warmup_cycles_since_clear": 5}
    assert _state(pids) == HealthConfirmationState.SENSOR_HEALTH_UNPROVEN_ABSTAIN


def test_flag_alone_is_no_c9_data() -> None:
    """NEW (correction 1; mutant: the flag counts as C9 data): the flag alone gives no C9 state."""
    assert _state(_FLAG) is None


def test_flag_dispatches_from_obd() -> None:
    """NEW: the flag is read from the OBD payload."""
    assert _PID_DISPATCH["clear_counters_unsupported_bool"] == (("obd", "clear_counters_unsupported_bool"),)
