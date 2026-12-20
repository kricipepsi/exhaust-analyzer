"""T-AUD-1027: the v7 loader no longer ferries the three unread catalyst inputs (T-AUD-986 removed them from the UI)."""

from __future__ import annotations

import csv

from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs

_DROPPED = ("mode06_catalyst_margin_pct", "pre_post_cat_hc_delta_ppm", "pre_post_cat_co_delta_pct")


def _row_with_obd() -> dict:
    with open(DEFAULT_CSV_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    probe = [r for r in rows if row_to_raw_inputs(r).get("obd")]
    assert probe, "no corpus row carries OBD inputs"
    row = dict(probe[0])
    row.update({"mode06_catalyst_margin_pct": "12.5", "obd_mode06_catalyst_margin_pct": "12.5",
                "pre_post_cat_hc_delta_ppm": "40", "pre_post_cat_co_delta_pct": "0.3",
                "catalyst_index_ratio": "0.4", "obd_catalyst_index_ratio": "0.4"})
    return row


def test_loader_drops_the_three_catalyst_inputs() -> None:
    raw = row_to_raw_inputs(_row_with_obd())
    gas = raw.get("gas") or {}
    obd = raw.get("obd") or {}
    for key in _DROPPED:
        assert key not in gas
        assert key not in obd
    # guard: the neighbouring advanced OBD field is still ferried, so the row did reach the advanced list
    assert "catalyst_index_ratio" in obd
