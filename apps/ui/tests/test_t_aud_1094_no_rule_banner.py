"""T-AUD-1094: a reading that no rule matches shows a grey 'not assessed' result, never the green healthy banner."""
from __future__ import annotations

from pathlib import Path

from comlab.schemas.response import OrchestratorFinalUIOutput
from registry.integration_shim import _translate_to_output

APP = Path(__file__).resolve().parents[1] / "app.py"
GREEN = "No fault detected."


def _show(reads_healthy: bool = False, non_starter: bool = False):
    from streamlit.testing.v1 import AppTest

    out = _translate_to_output(None, {}, non_starter, reads_healthy)
    out["diagnostic_verdict"].update(abstained=True, abstain_reason="no_rule")
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.session_state["diagnose_result"] = OrchestratorFinalUIOutput(**out)
    at.run()
    assert not at.exception
    text = " ".join(str(e.value) for e in [*at.info, *at.caption, *at.markdown])
    return [str(s.value) for s in at.success], [str(i.value) for i in at.info], text


def test_unknown_reading_is_grey() -> None:
    green, info, text = _show()
    assert GREEN not in green
    assert "Not assessed: the readings match no known fault or healthy pattern." in info
    assert "No diagnosis for these readings:" in text
    assert "OPTIMAL_HEALTH —" not in text and "non-start" not in text and '<span class="dx-badge">no_fault' not in text


def test_healthy_reading_stays_green() -> None:
    green, _info, text = _show(reads_healthy=True)
    assert GREEN in green
    assert "the gas reads healthy:" in text and "non-start" not in text


def test_non_starter_text_is_unchanged() -> None:
    green, _info, text = _show(non_starter=True)
    assert GREEN not in green
    assert "No confident non-start verdict:" in text and "NS-NO-RULE —" in text


def test_stored_code_is_named_on_the_page() -> None:
    """T-AUD-1109: the result page names the stored code and does not ask for codes that were entered."""
    from streamlit.testing.v1 import AppTest

    out = _translate_to_output(None, {}, False, False, ("P0299",))
    out["diagnostic_verdict"].update(abstained=True, abstain_reason="no_rule")
    at = AppTest.from_file(str(APP), default_timeout=120)
    at.session_state["diagnose_result"] = OrchestratorFinalUIOutput(**out)
    at.run()
    assert not at.exception
    text = " ".join(str(e.value) for e in [*at.info, *at.caption, *at.markdown])
    assert "but the ECU stored P0299" in text and "Start with the stored codes (P0299)" in text
    assert "add the fuel trims and stored DTCs" not in text


def test_advice_is_shown_except_on_healthy_gas() -> None:
    """T-AUD-1109: an abstained page says what to do next; the healthy no-rule page asks for nothing."""
    assert "add the fuel trims and stored DTCs" in _show()[2]
    assert "No repair action required" not in _show(reads_healthy=True)[2]
