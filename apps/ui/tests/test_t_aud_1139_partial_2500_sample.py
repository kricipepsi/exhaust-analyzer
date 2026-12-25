"""T-AUD-1139 — partial 2500 rpm (high-idle) gas sample refused by validate_widgets.

Tags: NEW fails on BASE before R1 adds the partial high-idle check in validate_widgets;
PIN passes on BASE and after.
"""

from __future__ import annotations

from typing import Any

import pytest
import ui_payload as up

GAS_LOW = {"gas_hc": 15, "gas_co": 0.05, "gas_co2": 15.2, "gas_o2": 0.2, "gas_nox": 20}
GAS_HIGH = {
    "gas_hc_high": 10,
    "gas_co_high": 0.05,
    "gas_co2_high": 15.3,
    "gas_o2_high": 0.1,
    "gas_nox_high": 20,
}
HIGH_KEYS = tuple(GAS_HIGH.keys())


def _widgets(**over: Any) -> dict[str, Any]:
    w: dict[str, Any] = {
        "vin": "",
        "dna_module": False,
        "gas_module": True,
        "obd_module": False,
        "dtc_module": False,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "triage_tier_1": "—",
        "triage_tier_2": "—",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
        "dtc_memory_status": "Normal",
        **GAS_LOW,
    }
    w.update(over)
    return w


def _high_issues(widgets: dict[str, Any]) -> list[up.FieldIssue]:
    return [issue for issue in up.validate_widgets(widgets) if issue.field in HIGH_KEYS]


@pytest.mark.parametrize("blank_key", HIGH_KEYS)
def test_new_single_blank_high_idle_field_is_refused(blank_key: str) -> None:
    """NEW: four of five 2500 rpm values filled -> one FieldIssue on the blank key."""
    sample = {**GAS_HIGH, blank_key: None}
    issues = _high_issues(_widgets(**sample))
    assert [i.field for i in issues] == [blank_key]
    assert "is required once any 2500 rpm gas value is entered." in issues[0].message


def test_new_single_zero_high_idle_value_requires_other_four() -> None:
    """NEW: a single 0 reading is not blank, so the other four 2500 rpm keys are required."""
    issues = _high_issues(_widgets(gas_hc_high=0, gas_co_high="  "))
    assert {i.field for i in issues} == set(HIGH_KEYS) - {"gas_hc_high"}


def test_pin_no_high_idle_values_passes() -> None:
    """PIN: no 2500 rpm gas value entered -> no high-idle FieldIssue."""
    assert _high_issues(_widgets()) == []


def test_pin_all_five_high_idle_values_passes() -> None:
    """PIN: all five 2500 rpm gas values entered -> no high-idle FieldIssue."""
    assert _high_issues(_widgets(**GAS_HIGH)) == []


def test_pin_gas_module_unticked_no_high_idle_issue() -> None:
    """PIN: GASLab unticked -> partial 2500 rpm values produce no high-idle FieldIssue."""
    assert _high_issues(_widgets(gas_module=False, gas_hc_high=900)) == []
