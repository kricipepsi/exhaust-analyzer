"""T-AUD-1082 — factory wideband upstream O₂ choice in basic mode and Hardware Overrides.

Tags: NEW fails on BASE before the R1-R4 edits; PIN passes on BASE and after.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import ui_payload as up

APP = Path(__file__).resolve().parents[1] / "app.py"
HIGH_DECODE_VIN = "VF7SA5FR8AW511081"
HEALTHY_GAS = {"gas_hc": 15, "gas_co": 0.05, "gas_co2": 15.2, "gas_o2": 0.1, "gas_nox": 20}
HEALTHY_OBD = {
    "obd_shrtft1": 0.0,
    "obd_longft1": 0.0,
    "obd_engine_rpm": 800,
    "obd_coolant_temp_c": 90.0,
    "obd_calculated_engine_load_pct": 25.0,
    "obd_fuel_sys_status": "CL",
}


def _basic_widgets(**over: Any) -> dict[str, Any]:
    w: dict[str, Any] = {
        "vin": "",
        "dna_module": False,
        "use_decoded_dna": False,
        "vin_confidence": "NONE",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
    }
    w.update(over)
    return w


def _high_widgets(**over: Any) -> dict[str, Any]:
    w: dict[str, Any] = {
        "vin": HIGH_DECODE_VIN,
        "dna_module": True,
        "use_decoded_dna": True,
        "vin_confidence": "HIGH",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
    }
    w.update(over)
    return w


# (a) basic payload — 3 cases (1 PIN, 2 NEW)
def test_basic_payload_narrowband() -> None:
    """PIN: basic mode NARROWBAND 0.45 sends pid_oxygen_sensor_volts 0.45 and overrides NARROWBAND."""
    payload = up.build_diagnose_payload(
        _basic_widgets(active_upstream_o2_type="NARROWBAND", obd_upstream_o2_val=0.45)
    )
    assert payload["obd"]["pid_oxygen_sensor_volts"] == 0.45
    assert payload["overrides"] == {"upstream_o2_type": "NARROWBAND"}


def test_basic_payload_wideband_lambda() -> None:
    """NEW: basic mode WIDEBAND_LAMBDA 1.02 sends pid_wideband_equivalence_ratio 1.02 and overrides WIDEBAND_LAMBDA."""
    payload = up.build_diagnose_payload(
        _basic_widgets(active_upstream_o2_type="WIDEBAND_LAMBDA", obd_upstream_o2_val=1.02)
    )
    assert payload["obd"]["pid_wideband_equivalence_ratio"] == 1.02
    assert payload["overrides"] == {"upstream_o2_type": "WIDEBAND_LAMBDA"}


def test_basic_payload_wideband_afr() -> None:
    """NEW: basic mode WIDEBAND_AFR 14.7 sends pid_wideband_equivalence_ratio 1.0 and overrides WIDEBAND_AFR."""
    payload = up.build_diagnose_payload(
        _basic_widgets(active_upstream_o2_type="WIDEBAND_AFR", obd_upstream_o2_val=14.7)
    )
    assert payload["obd"]["pid_wideband_equivalence_ratio"] == 1.0
    assert payload["overrides"] == {"upstream_o2_type": "WIDEBAND_AFR"}


# (b) override payload — 4 cases (2 PIN, 2 NEW)
def test_override_payload_narrowband() -> None:
    """PIN: HIGH decode override 'Narrowband 0-1V (OEM)' sends overrides.upstream_o2_type NARROWBAND."""
    payload = up.build_diagnose_payload(
        _high_widgets(override_upstream_o2_type="Narrowband 0-1V (OEM)")
    )
    assert payload["overrides"] == {"upstream_o2_type": "NARROWBAND"}


def test_override_payload_wideband_lambda() -> None:
    """NEW: HIGH decode override 'Wideband lambda' sends overrides.upstream_o2_type WIDEBAND_LAMBDA."""
    payload = up.build_diagnose_payload(
        _high_widgets(override_upstream_o2_type="Wideband lambda")
    )
    assert payload["overrides"] == {"upstream_o2_type": "WIDEBAND_LAMBDA"}


def test_override_payload_wideband_afr() -> None:
    """NEW: HIGH decode override 'Wideband AFR' sends overrides.upstream_o2_type WIDEBAND_AFR."""
    payload = up.build_diagnose_payload(
        _high_widgets(override_upstream_o2_type="Wideband AFR")
    )
    assert payload["overrides"] == {"upstream_o2_type": "WIDEBAND_AFR"}


def test_override_payload_wideband_nb_sim() -> None:
    """PIN: HIGH decode override 'Wideband NB-Sim (Aftermarket)' sends overrides.upstream_o2_type WIDEBAND_NB_SIM."""
    payload = up.build_diagnose_payload(
        _high_widgets(override_upstream_o2_type="Wideband NB-Sim (Aftermarket)")
    )
    assert payload["overrides"] == {"upstream_o2_type": "WIDEBAND_NB_SIM"}


# (c) wired.diagnose in basic mode with WIDEBAND_LAMBDA — 1 NEW case
def test_diagnose_basic_mode_wideband_lambda_nf001() -> None:
    """NEW: wired.diagnose in basic mode with empty VIN, healthy gas/trims and WIDEBAND_LAMBDA 1.0 returns NF-001."""
    from wired import diagnose

    payload = up.build_diagnose_payload(
        _basic_widgets(
            active_upstream_o2_type="WIDEBAND_LAMBDA",
            obd_upstream_o2_val=1.0,
            **HEALTHY_GAS,
            **HEALTHY_OBD,
        )
    )
    verdict = diagnose(payload).diagnostic_verdict
    assert verdict.fault_code == "NF-001"


# (d) AppTest basic mode unit switch clears typed value — 1 NEW case
def test_apptest_basic_mode_switch_clears_value() -> None:
    """NEW: basic mode typing 0.9 V then switching to lambda or AFR shows only that unit's field with value None."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    at.number_input(key="obd_o2_up").set_value(0.9)
    at.run()
    assert not at.exception

    at.selectbox(key="basic_upstream_o2_type").select("Wideband lambda")
    at.run()
    assert not at.exception
    up_fields = [n for n in at.number_input if n.label.startswith("Upstream O₂")]
    assert [(n.label, n.value) for n in up_fields] == [("Upstream O₂ (λ)", None)]

    at.selectbox(key="basic_upstream_o2_type").select("Wideband AFR")
    at.run()
    assert not at.exception
    up_fields = [n for n in at.number_input if n.label.startswith("Upstream O₂")]
    assert [(n.label, n.value) for n in up_fields] == [("Upstream O₂ (AFR)", None)]


# (e) AppTest HIGH decode VIN override options — 1 NEW case
def test_apptest_high_decode_override_options() -> None:
    """NEW: HIGH decode VIN hides basic selector, lists five override options, and AFR override shows AFR input."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    at.text_input(key="vin_input").input(HIGH_DECODE_VIN)
    at.run()
    assert not at.exception
    assert not [s for s in at.selectbox if s.key == "basic_upstream_o2_type"]

    overrides = [s for s in at.selectbox if s.label == "Upstream O₂ type override"]
    assert len(overrides) == 1
    assert list(overrides[0].options) == [
        "Auto (VIN-decoded)",
        "Narrowband 0-1V (OEM)",
        "Wideband lambda",
        "Wideband AFR",
        "Wideband NB-Sim (Aftermarket)",
    ]

    overrides[0].select("Wideband AFR")
    at.run()
    assert not at.exception
    up_fields = [n for n in at.number_input if n.label.startswith("Upstream O₂")]
    assert [n.label for n in up_fields] == ["Upstream O₂ (AFR)"]


# (f) Help tooltips name the scan-tool PIDs — 1 NEW case
def test_help_tooltips_name_scan_tool_pids() -> None:
    """NEW: both upstream O₂ tooltips contain $14-$1B, $24-$2B and $34-$3B, and name a standalone ECU (T-AUD-1087)."""
    for key in ("basic_upstream_o2_type", "override_upstream_o2_type"):
        tip = up.FIELD_HELP[key].get_tooltip()
        for token in ("$14-$1B", "$24-$2B", "$34-$3B"):
            assert token in tip
        assert "standalone ECU" in tip
