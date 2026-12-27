from __future__ import annotations

import io
from contextlib import redirect_stdout

from wired import diagnose
from wired.composition import _build_fallback_vin_dna, _run_gaslab
from wired.run_case import load_case, main

KNOWN_BLOCKED_CASES = (
    # T-AUD-1323: gas names no worn part, so the three oil fixtures no longer reach their MW code
    ("MW-001", "OPTIMAL_HEALTH"),
    ("MW-002", "RM-001"),  # idle CO 0.9 % with a clean 2500 RPM reading
    ("MW-009", "OPTIMAL_HEALTH"),
    ("MW-008", "OPTIMAL_HEALTH"),  # T-AUD-1096: no rule fires (shown as not assessed); was MF-001 on HC alone
)


def test_run_case_cli_prints_fault_code() -> None:
    """The public CLI entry point runs one fixture and prints verdict fields."""
    stdout = io.StringIO()

    with redirect_stdout(stdout):
        exit_code = main(["--case", "MW-002"])

    output = stdout.getvalue()
    assert exit_code == 0
    assert "fault_code=RM-001" in output  # T-AUD-1323: no longer MW-002
    assert "confidence=" in output


def test_known_blocked_oil_cases_document_current_non_route() -> None:
    """Each oil fixture asserts its documented non-route."""
    for case_id, expected_non_route in KNOWN_BLOCKED_CASES:
        result = diagnose(load_case(case_id))

        assert result.diagnostic_verdict.fault_code == expected_non_route


def test_pcv_captures_gaslab_chemical_state() -> None:
    """PCV follows the ruling's non-POA known-blocked branch in the live tree."""
    raw_inputs = load_case("MW-008")
    gas_output = _run_gaslab(raw_inputs["gas"], _build_fallback_vin_dna(raw_inputs["vin"]))

    assert gas_output.chemical_state == "INCOMPLETE_OXIDATION"
    assert diagnose(raw_inputs).performance_analytics.severity_level == "NOT_ASSESSED"  # T-AUD-1096
