"""Regression test for T-AUD-1022: v7 case era2_012 (ECT -40 C, P0116) is not aborted."""

from __future__ import annotations

import csv

from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs
from wired import diagnose


def _load_v7_row(case_id: str) -> dict[str, str]:
    with DEFAULT_CSV_PATH.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row.get("case_id") == case_id:
                return row
    raise LookupError(f"Case {case_id!r} not found in {DEFAULT_CSV_PATH}")


def test_era2_012_ect_floor_not_aborted_and_routes_sensor_fault() -> None:
    """v7 era2_012 (ECT -40 C, P0116) through default diagnose() is diagnosed as sensor_fault."""
    row = _load_v7_row("era2_012")
    raw_inputs = row_to_raw_inputs(row)

    result = diagnose(raw_inputs)

    assert result.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert result.diagnostic_verdict.fault_family == "sensor_fault"
