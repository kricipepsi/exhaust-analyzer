"""T-AUD-800 (logic defect T-AUD-672 D9): the six workshop trim channels follow the live-trim gate.

A blocked ``trim_analytics_gate`` or an open loop drops the live trims (COMLab_BDD; T-COMA-13); the C2/C5/C9 workshop
trims bypassed that gate, so a cold open-loop session scored RM-001 at 1.00 on frozen trims.
"""

from __future__ import annotations

from typing import Any

import pytest

from registry.integration_shim import _resolve_pid_from_payload

_WORKSHOP = ("stft_idle_pct", "ltft_idle_pct", "stft_2500_pct", "ltft_2500_pct", "stft_load_pct", "ltft_load_pct")


def _payload(**obd: Any) -> dict[str, Any]:
    return {"obd_live_data": {**{pid: -9.0 for pid in _WORKSHOP}, **obd}}


@pytest.mark.parametrize("pid", _WORKSHOP)
def test_blocked_gate_drops_workshop_trim(pid: str) -> None:
    """NEW: kills any one channel left out of ``_GATED_LIVE_TRIMS``."""
    assert _resolve_pid_from_payload(_payload(trim_analytics_gate="BLOCKED_COLD_ENGINE"), pid) is None


@pytest.mark.parametrize("pid", _WORKSHOP)
def test_valid_gate_keeps_workshop_trim(pid: str) -> None:
    """PIN: a VALID gate keeps the value."""
    assert _resolve_pid_from_payload(_payload(trim_analytics_gate="VALID"), pid) == -9.0
