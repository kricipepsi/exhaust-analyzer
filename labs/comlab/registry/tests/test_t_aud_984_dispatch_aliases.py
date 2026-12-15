"""T-AUD-984 (logic defect T-AUD-672 D13): ``_PID_DISPATCH`` drops the unread ``maf`` and ``downstream_o2_v`` keys."""

from __future__ import annotations

from registry.integration_shim import _PID_DISPATCH


def test_unread_alias_keys_dropped() -> None:
    """NEW: kills ``maf`` or ``downstream_o2_v`` restored to ``_PID_DISPATCH``."""
    assert {"maf", "downstream_o2_v"} & set(_PID_DISPATCH) == set()


def test_o2_downstream_keeps_measured_source() -> None:
    assert _PID_DISPATCH["o2_downstream"] == (("obd", "downstream_o2_v"),)
