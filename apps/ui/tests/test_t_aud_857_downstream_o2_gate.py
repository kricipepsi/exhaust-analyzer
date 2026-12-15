"""T-AUD-857: C4 downstream_o2_v is gated on the downstream sensor and never overwrites the basic value.

Audits T-AUD-677 D5 and T-AUD-780 D3 (FieldMap sections 1.6 and 12: downstream O2 only when present).
"""

from __future__ import annotations

from ui_payload import build_diagnose_payload

_BASE = {
    "vin": "",
    "gas_module": False,
    "obd_module": True,
    "active_number_of_banks": 1,
    "active_upstream_o2_type": "NARROWBAND",
    "obd_engine_rpm": 800,
    "obd_coolant_temp_c": 90.0,
    "obd_shrtft1": 2.0,
    "obd_longft1": 1.0,
    "obd_upstream_o2_val": 0.45,
    "obd_fuel_sys_status": "CL",
}


def _obd(**w):
    return build_diagnose_payload({**_BASE, **w})["obd"]


def test_no_downstream_sensor_drops_c4_value():
    assert "downstream_o2_v" not in _obd(active_downstream_o2_present=False, downstream_o2_v=0.70)


def test_basic_value_wins_over_c4():
    obd = _obd(active_downstream_o2_present=True, obd_downstream_o2_v=0.20, downstream_o2_v=0.70)
    assert obd["downstream_o2_v"] == 0.20


def test_c4_value_used_when_basic_blank_and_sensor_present():
    assert _obd(active_downstream_o2_present=True, downstream_o2_v=0.70)["downstream_o2_v"] == 0.70
