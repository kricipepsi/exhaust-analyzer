"""T-AUD-856 (logic defects T-AUD-677 D4, T-AUD-780 D6): the B1S1 freeze-frame voltage is gated on the upstream
sensor (B1S1 is upstream, `ff_o2_voltage_b1s1` help), not on the downstream one."""

from __future__ import annotations

from ui_payload import build_diagnose_payload


def _ff(**over: object) -> dict:
    widgets = {"dtc_module": True, "dtc_confirmed": "P0171", "active_upstream_o2_type": "NARROWBAND",
               "active_downstream_o2_present": False, "ff_add_extended": True, "ff_o2_voltage_b1s1": 0.45}
    widgets.update(over)
    return build_diagnose_payload(widgets)["dtc"].get("raw_freeze_frame") or {}


def test_b1s1_kept_without_downstream_sensor() -> None:
    """Kills: the gate on active_downstream_o2_present."""
    assert _ff()["o2_voltage_b1s1"] == 0.45


def test_b1s1_dropped_without_upstream_sensor() -> None:
    assert "o2_voltage_b1s1" not in _ff(active_upstream_o2_type="NONE", active_downstream_o2_present=True)
