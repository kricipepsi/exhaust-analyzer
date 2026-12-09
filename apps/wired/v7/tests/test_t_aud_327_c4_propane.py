"""T-AUD-327: C4 bias vs lean rests on the propane response alone, with no downstream O2 voltage gate."""

from __future__ import annotations

import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parents[4]
COMLAB_ROOT = WORKSPACE_ROOT / "labs/comlab"
if str(COMLAB_ROOT) not in sys.path:
    sys.path.insert(0, str(COMLAB_ROOT))

import pytest  # noqa: E402
from registry.integration_shim import C4SignalState, _c4_signal_state, _Observation  # noqa: E402

# No LEAK: CO2 >= 12 %, delta STFT 0, no tailpipe O2 elevation.
_NO_LEAK = {"co2_idle_pct": 14.0, "stft_idle_pct": 0.0, "stft_2500_pct": 0.0}


def _obs(**pids: float | None) -> _Observation:
    """Build a no-leak observation with the given C4 PIDs (None values are left out)."""
    return _Observation(obd_pids={**_NO_LEAK, **{k: v for k, v in pids.items() if v is not None}})


@pytest.mark.parametrize(
    ("downstream_o2_v", "propane", "expected"),
    [
        # Healthy-cat downstream voltage (S037: 0.45-0.85 V) no longer blocks bias.
        (0.5, -10.0, C4SignalState.PERSIST_BIAS),
        # A high downstream voltage no longer blocks a real lean.
        (0.6, -20.0, C4SignalState.PERSIST_LEAN),
        # An unmeasured propane response is unknown, not "no response".
        (0.8, None, C4SignalState.ABSTAIN),
        # The -15.0 edge is lean (kills <= -> <).
        (None, -15.0, C4SignalState.PERSIST_LEAN),
        (None, -14.9, C4SignalState.PERSIST_BIAS),
    ],
)
def test_c4_state_from_propane_only(
    downstream_o2_v: float | None, propane: float | None, expected: C4SignalState
) -> None:
    obs = _obs(downstream_o2_v=downstream_o2_v, propane_trim_shift_pct=propane)
    assert _c4_signal_state(obs) is expected
