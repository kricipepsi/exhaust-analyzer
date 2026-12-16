"""T-AUD-884 (T-AUD-780 D4): Mode $06 monitor rows keep their values after a delete.

The monitor widgets were keyed on the list index, so after ``monitors.pop(i)`` the kept row read the deleted row's
widget state. Each row now has a stable row id.
Tags: NEW fails on the base 28666d97 (deleting row #1 leaves MID_01_TID_01 -20.0).
"""
from __future__ import annotations

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"


def _add_rows(at: AppTest, rows: list[tuple[str, float]]) -> None:
    for _ in rows:
        [b for b in at.button if b.label.startswith("➕")][0].click()
        at.run()
    for n, (mon_id, margin) in enumerate(rows, start=1):
        [w for w in at.text_input if w.label == f"Monitor ID #{n}"][0].input(mon_id)
        [w for w in at.number_input if w.label == f"Margin (%) #{n}"][0].set_value(margin)
    at.run()


def _shown(at: AppTest) -> list[tuple[object, object]]:
    ids = [w.value for w in at.text_input if w.label.startswith("Monitor ID #")]
    margins = [w.value for w in at.number_input if w.label.startswith("Margin (%) #")]
    return list(zip(ids, margins))


def test_delete_first_row_keeps_second_row_values() -> None:
    """NEW: rows MID_01_TID_01 -20.0 and MID_21_TID_01 30.0, delete row #1: MID_21_TID_01 30.0 stays."""
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    _add_rows(at, [("MID_01_TID_01", -20.0), ("MID_21_TID_01", 30.0)])
    [b for b in at.button if b.label == "🗑️"][0].click()
    at.run()
    at.run()
    assert not at.exception, at.exception
    assert _shown(at) == [("MID_21_TID_01", 30.0)]
    assert list(at.session_state["monitors"]) == [{"monitor_id": "MID_21_TID_01", "margin_pct": 30.0}]


def test_delete_last_row_keeps_first_row_values() -> None:
    """GUARD: delete row #2: MID_01_TID_01 -20.0 stays (passes on the base too)."""
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    _add_rows(at, [("MID_01_TID_01", -20.0), ("MID_21_TID_01", 30.0)])
    [b for b in at.button if b.label == "🗑️"][1].click()
    at.run()
    at.run()
    assert not at.exception, at.exception
    assert _shown(at) == [("MID_01_TID_01", -20.0)]
