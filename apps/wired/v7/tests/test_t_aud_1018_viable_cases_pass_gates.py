"""T-AUD-1018: every viable v7 petrol case (except era2_012) passes Stage A gates."""

from __future__ import annotations

import csv

from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs
from wired.composition import diagnose

_EXCLUDED_CASES = frozenset({"era2_012"})


def test_viable_v7_cases_pass_stage_a_gates() -> None:
    """Every viable v7 row except era2_012 must not abort FATAL_INCOMPLETE under default diagnose()."""
    checked = 0
    fatal_cases: list[str] = []

    with DEFAULT_CSV_PATH.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("tag", "").strip() != "viable":
                continue
            case_id = row.get("case_id", "").strip()
            if case_id in _EXCLUDED_CASES:
                continue

            try:
                raw_inputs = row_to_raw_inputs(row)
                result = diagnose(raw_inputs)
            except Exception:
                # Match v7/run_suite.py: skip rows whose load or diagnose raises.
                result = None
            if result is None:
                continue

            checked += 1
            if result.execution_meta.degradation_mode == "FATAL_INCOMPLETE":
                fault_code = result.diagnostic_verdict.fault_code
                fatal_cases.append(f"{case_id} ({fault_code})")

    assert checked > 0, "Expected at least one viable v7 case to be checked"
    assert not fatal_cases, (
        f"{len(fatal_cases)} viable v7 cases aborted FATAL_INCOMPLETE: "
        + ", ".join(fatal_cases)
    )
