"""T-AUD-677 D2 (T-AUD-855): the payload emits the five C9 counters as int, not float (CHARTER B1).

Tags: NEW fails on the base 57c18af9 (every counter was float; 1186 km gave 737.0).
"""
from __future__ import annotations

import pytest
from ui_payload import build_diagnose_payload

COUNTERS = ("stored_dtc_count", "pending_dtc_count", "permanent_dtc_count", "warmup_cycles_since_clear",
            "miles_since_clear")


def _obd(**fields: object) -> dict:
    w = {"vin": "WVWZZZ1KZ6W000001", "dna_module": False, "gas_module": False, "obd_module": True,
         "dtc_module": False, **fields}
    return build_diagnose_payload(w).get("obd", {})


def test_km_1186_gives_int_737_miles() -> None:
    """NEW (decisive): 1186 km / 1.609344 = 736.94, sent as the int 737."""
    miles = _obd(km_since_clear=1186)["miles_since_clear"]
    assert type(miles) is int
    assert miles == 737


def test_the_five_counters_are_int() -> None:
    """NEW: every C9 counter is int."""
    obd = _obd(stored_dtc_count=3, pending_dtc_count=0, permanent_dtc_count=1, warmup_cycles_since_clear=13,
               km_since_clear=1186)
    assert {k: type(obd[k]).__name__ for k in COUNTERS} == dict.fromkeys(COUNTERS, "int")


def test_whole_float_and_text_become_int() -> None:
    """NEW: a whole value given as float or text is sent as int."""
    obd = _obd(stored_dtc_count=2.0, warmup_cycles_since_clear="40")
    assert type(obd["stored_dtc_count"]) is int and obd["stored_dtc_count"] == 2
    assert type(obd["warmup_cycles_since_clear"]) is int and obd["warmup_cycles_since_clear"] == 40


@pytest.mark.parametrize("val", [2.5, float("nan")])
def test_non_whole_counter_raises(val: float) -> None:
    """NEW: a non-whole count is rejected with ValueError, as bad text is; it is not truncated."""
    with pytest.raises(ValueError):
        _obd(pending_dtc_count=val)


@pytest.mark.parametrize("val", [None, ""])
def test_empty_counter_sends_nothing(val: object) -> None:
    """Guard: an empty counter sends no key."""
    assert "permanent_dtc_count" not in _obd(permanent_dtc_count=val, stored_dtc_count=1)
