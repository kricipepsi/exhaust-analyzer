"""T-AUD-986: the UI neither offers nor ferries the three unread catalyst inputs.

Tags: NEW fails on the base 590f09fa (build_diagnose_payload puts the three keys in gas/obd).
"""

from __future__ import annotations

import ui_payload as up

UNREAD_GAS_KEYS = ("pre_post_cat_hc_delta_ppm", "pre_post_cat_co_delta_pct")
UNREAD_OBD_KEYS = ("mode06_catalyst_margin_pct",)


def test_payload_omits_unread_catalyst_inputs() -> None:
    """NEW: build_diagnose_payload omits all three unread catalyst keys from gas and obd."""
    widgets = {
        "vin": "WBA4W9C5ZLYYYYYYY",
        "dna_module": True,
        "gas_module": True,
        "obd_module": True,
        "gas_hc": 80,
        "gas_co": 0.3,
        "gas_co2": 14.8,
        "gas_o2": 0.3,
        "gas_nox": 50,
        "mode06_catalyst_margin_pct": 12.5,
        "catalyst_index_ratio": 0.25,
        "pre_post_cat_hc_delta_ppm": 90.0,
        "pre_post_cat_co_delta_pct": 0.8,
    }
    payload = up.build_diagnose_payload(widgets)
    gas = payload.get("gas", {})
    obd = payload.get("obd", {})
    for key in UNREAD_GAS_KEYS:
        assert key not in gas
        assert key not in obd
    for key in UNREAD_OBD_KEYS:
        assert key not in gas
        assert key not in obd
    assert obd["catalyst_index_ratio"] == 0.25
