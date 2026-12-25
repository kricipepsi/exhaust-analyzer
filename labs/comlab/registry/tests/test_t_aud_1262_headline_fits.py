"""T-AUD-1262: many open signs or stored codes never push the no-rule headline past its 140-character field.

Since T-AUD-1259 a pending code, the MIL and a failed monitor together made a 150+ character headline, and pydantic
raised out of diagnose. Tags: NEW fails on the base; PIN passes on the base and after.
"""

from __future__ import annotations

import pytest

import registry.integration_shim as shim
from registry.integration_shim import _UNKNOWN_NAME, _translate_to_output

_SIGNS = ("pending code P0301, P0304", "the MIL on", "2 pending code(s) counted",
          "a failed monitor (Mode $06 margin -12.5 %)")
_CODES = tuple(f"P0{n}" for n in range(300, 316))


def test_fit_text_cuts_at_a_list_boundary() -> None:
    """NEW: the cut ends at a separator, adds " ...", and stays within the limit."""
    text = "aaaa, bbbb, cccc, dddd"
    assert shim._fit_text(text, 15) == "aaaa, bbbb ..."
    assert shim._fit_text("aa; bb, cc, ddddd", 16) == "aa; bb, cc ..."  # the later comma wins over the semicolon
    assert shim._fit_text("abcdefghijklmnopqrstuvwxyz", 12) == "abcdefgh ..."  # no separator: hard cut
    assert shim._fit_text(text, 100) == text


@pytest.mark.parametrize(("codes", "signs"), [((), _SIGNS), (_CODES, ()), (_CODES, _SIGNS)],
                         ids=["signs", "codes", "codes_and_signs"])
def test_long_headline_fits_and_full_text_kept(codes, signs) -> None:
    """NEW: the headline fits 140 and the failure mode 280; fault_name and the advice keep everything."""
    out = _translate_to_output(None, {}, False, False, codes, signs)
    verdict = out["diagnostic_verdict"]
    assert len(verdict["display_headline"]) <= 140
    assert verdict["display_headline"].startswith(_UNKNOWN_NAME)
    assert verdict["display_headline"].endswith(" ...")
    assert len(out["fault_enrichment"]["mechanical_failure_mode"]) <= 280
    for item in (*signs, *codes):
        assert item in verdict["fault_name"]


def test_router_output_validates() -> None:
    """NEW: the long no-rule output builds the COMLab response model (the crash)."""
    from comlab.schemas.response import OrchestratorFinalUIOutput

    OrchestratorFinalUIOutput(**_translate_to_output(None, {}, False, False, (), _SIGNS))


def test_short_headline_unchanged() -> None:
    """PIN: a headline that fits is not touched."""
    verdict = _translate_to_output(None, {}, False, False, (), ("the MIL on",))["diagnostic_verdict"]
    assert verdict["display_headline"] == f"{_UNKNOWN_NAME}, but the car reports the MIL on"
