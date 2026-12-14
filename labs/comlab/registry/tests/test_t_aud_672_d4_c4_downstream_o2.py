"""T-AUD-795 (logic defect T-AUD-672 D4): ``downstream_o2_v`` alone does not activate C4.

T-AUD-327 removed the only C4 check that read it, yet it still counted as C4 data, so C4 ran on defaults (LEAK)
and overrode a C5 vacuum-leak pattern.
"""

from __future__ import annotations

from registry.integration_shim import C4SignalState, _c4_signal_state, _Observation


def _obs(pids: dict[str, float]) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids=pids)


def test_downstream_o2_alone_gives_no_c4() -> None:
    """NEW: kills ``downstream_o2_v`` restored to the C4 presence check."""
    assert _c4_signal_state(_obs({"downstream_o2_v": 0.1, "stft_idle_pct": 2.0, "stft_2500_pct": 1.0})) is None


def test_c4_distinct_column_still_activates_c4() -> None:
    """PIN: a C4 gas column (tailpipe O2 elevation) still gives a C4 state."""
    state = _c4_signal_state(_obs({"tailpipe_o2_elevation_pct": 0.0, "downstream_o2_v": 0.1}))
    assert isinstance(state, C4SignalState)
