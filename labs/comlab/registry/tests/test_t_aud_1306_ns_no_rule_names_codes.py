"""T-AUD-1306 (T-AUD-1236): NS-NO-RULE advice names stored codes and open signs."""

from __future__ import annotations

import pytest

from registry.integration_shim import (
    _NON_STARTER_NO_RULE_REMEDIATION,
    _translate_to_output,
)


@pytest.mark.parametrize(
    ("stored_codes", "open_signs", "expected"),
    [
        (
            ("P0340",),
            (),
            "Start with what the car reports (P0340): test the circuit or part that each code names, "
            "then check the freeze frame, fuel delivery, spark and crank sensing.",
        ),
        (
            (),
            ("pending code P0230",),
            "The car itself reports a fault (pending code P0230): read the stored DTCs and the freeze frame, "
            "then check fuel delivery, spark and crank sensing.",
        ),
        (
            (),
            ("the MIL on",),
            "The car itself reports a fault (the MIL on): read the stored DTCs and the freeze frame, "
            "then check fuel delivery, spark and crank sensing.",
        ),
        (
            ("P0340",),
            ("the MIL on",),
            "Start with what the car reports (P0340, the MIL on): test the circuit or part that each code names, "
            "then check the freeze frame, fuel delivery, spark and crank sensing.",
        ),
        (
            (),
            (),
            _NON_STARTER_NO_RULE_REMEDIATION,
        ),
    ],
)
def test_ns_no_rule_names_reported_codes_and_open_signs(
    stored_codes: tuple[str, ...],
    open_signs: tuple[str, ...],
    expected: str,
) -> None:
    """T-AUD-1306 (T-AUD-1236): NS-NO-RULE names what the car reports; empty keeps fixed text."""
    out = _translate_to_output(
        None,
        {},
        non_starter_gate=True,
        stored_codes=stored_codes,
        open_signs=open_signs,
    )
    assert out["diagnostic_verdict"]["fault_code"] == "NS-NO-RULE"
    assert out["diagnostic_verdict"]["actionable_remediation"] == expected
    assert out["fault_enrichment"]["ui_remediation_steps"] == [expected]
