"""T-AUD-1150 — two-bank OBD decode requires STFT B2 and LTFT B2 in validate_widgets.

Tags: NEW fails on BASE before R1 adds the bank-2 trim requirement in validate_widgets;
PIN passes on BASE and after.
"""

from __future__ import annotations

from typing import Any

import pytest
import ui_payload as up

OBD5 = {
    "obd_upstream_o2_val": 0.45,
    "obd_shrtft1": 1.0,
    "obd_longft1": 2.0,
    "obd_engine_rpm": 800,
    "obd_coolant_temp_c": 90.0,
}
BANK2_TRIMS = {
    "obd_shrtft2": 1.0,
    "obd_longft2": 1.5,
}
BANK2_KEYS = tuple(BANK2_TRIMS.keys())


def _widgets(**over: Any) -> dict[str, Any]:
    w: dict[str, Any] = {
        "vin": "",
        "dna_module": False,
        "gas_module": False,
        "obd_module": True,
        "dtc_module": False,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "triage_tier_1": "—",
        "triage_tier_2": "—",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
        "dtc_memory_status": "Normal",
        **OBD5,
    }
    w.update(over)
    return w


def _bank2_issues(widgets: dict[str, Any]) -> list[up.FieldIssue]:
    return [issue for issue in up.validate_widgets(widgets) if issue.field in BANK2_KEYS]


@pytest.mark.parametrize(
    ("blank_key", "expected_label"),
    [
        ("obd_shrtft2", "STFT B2 (%)"),
        ("obd_longft2", "LTFT B2 (%)"),
    ],
)
def test_new_two_banks_blank_trim_is_refused(blank_key: str, expected_label: str) -> None:
    """NEW: two banks with one bank-2 trim blank -> FieldIssue on that key naming the field."""
    sample = {**BANK2_TRIMS, blank_key: None}
    issues = _bank2_issues(_widgets(active_number_of_banks=2, **sample))
    assert [i.field for i in issues] == [blank_key]
    assert issues[0].message == f"{expected_label} is required once any OBD value is entered."


def test_new_two_banks_both_blank_refuses_both() -> None:
    """NEW: two banks with both bank-2 trims blank -> FieldIssue on both keys."""
    issues = _bank2_issues(_widgets(active_number_of_banks=2, obd_shrtft2="", obd_longft2="  "))
    assert {i.field for i in issues} == set(BANK2_KEYS)


def test_pin_two_banks_both_filled_passes() -> None:
    """PIN: two banks with both bank-2 trims filled (including 0.0) -> no issues."""
    assert up.validate_widgets(_widgets(active_number_of_banks=2, obd_shrtft2=0.0, obd_longft2=0.0)) == []


def test_pin_one_bank_both_blank_passes() -> None:
    """PIN: one bank with both bank-2 trims blank -> no issues."""
    assert up.validate_widgets(_widgets(active_number_of_banks=1)) == []
