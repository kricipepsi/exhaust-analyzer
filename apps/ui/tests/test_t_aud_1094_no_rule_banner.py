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
