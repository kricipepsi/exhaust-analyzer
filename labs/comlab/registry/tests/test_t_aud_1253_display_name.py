"""T-AUD-1253: a rule's optional ``display_name`` is the mechanic-facing name on the card; the description stays the note.

Tags: NEW fails on the base (no ``display_name`` field); PIN passes on the base and after.
"""

from __future__ import annotations

from pathlib import Path

import pydantic
import pytest

import registry.integration_shim as shim
from registry.integration_shim import _load_all_rulesets, _translate_to_output

_NAME = "Worn piston rings burning oil"


def _rule(rule_id: str = "MW-001"):
    rules = _load_all_rulesets(Path(shim.__file__).parent / "rules")
    return next(r for r in rules if r.rule_id == rule_id)


def test_display_name_is_shown_on_the_card():
    """NEW: fault_name, display_headline and ui_diagnostic_string carry display_name."""
    rule = _rule()
    named = type(rule).model_validate({**rule.model_dump(), "display_name": _NAME})
    out = _translate_to_output((named, 0.9), {})
    verdict = out["diagnostic_verdict"]
    assert (verdict["fault_name"], verdict["display_headline"], out["ui_diagnostic_string"]) == (_NAME, _NAME, _NAME)


def test_description_stays_the_engineering_note():
    """NEW: with a display_name the mechanical failure mode keeps the description."""
    rule = _rule()
    named = type(rule).model_validate({**rule.model_dump(), "display_name": _NAME})
    out = _translate_to_output((named, 0.9), {})
    assert out["fault_enrichment"]["mechanical_failure_mode"] == rule.description[:280]


@pytest.mark.parametrize(
    ("bad", "reason"),
    [("x" * 81, "at most 80"), ("Fix from T-AUD-1243", "internal token"),
     ("EGR_STUCK_OPEN chemistry", "internal token"), ("", "at least 1"), (" \t ", "blank")],
    ids=["too_long", "task_id", "state_name", "empty", "blank"],
)
def test_display_name_rejects_internal_text(bad, reason):
    """NEW: over 80 characters, a task id, a GASLab state name, an empty or a blank name is refused at load (T-AUD-1258)."""
    rule = _rule()
    with pytest.raises(pydantic.ValidationError, match=reason):
        type(rule).model_validate({**rule.model_dump(), "display_name": bad})


def test_rule_without_display_name_shows_the_description():
    """PIN: a rule without display_name is unchanged (fault_name and headline from the description)."""
    named = _rule()
    rule = type(named).model_validate({**named.model_dump(), "display_name": None})
    out = _translate_to_output((rule, 0.9), {})
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_name"] == rule.description
    assert verdict["display_headline"] == rule.description[:140]
    assert out["fault_enrichment"]["mechanical_failure_mode"] == rule.description[:280]
