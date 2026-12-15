"""T-AUD-777 D1 (dtcs split on , | ;) and D3 (blank family is out of scope unless an invalid-input case)."""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "tools" / "build_corpus.py"
_spec = importlib.util.spec_from_file_location("t_aud_777_build_corpus_test", _SRC)
assert _spec is not None and _spec.loader is not None
build_corpus = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = build_corpus  # pydantic resolves CaseMeta's annotations through the module
_spec.loader.exec_module(build_corpus)

_DTC_REGEX = re.compile(r"^[BCPU][0-3][0-9A-F]{3}$")  # vocab: comlab/schemas/vocabulary.py DTC_REGEX


def test_case_018_pipe_splits_into_codes() -> None:
    meta = build_corpus.classify_case(
        {"case_id": "case_018", "expected_top_fault_family": "lean_condition", "dtcs": "P0171|P0300"}, None, {}
    )
    assert meta.dtcs == ["P0171", "P0300"]
    assert all(_DTC_REGEX.match(code) for code in meta.dtcs)


def test_comma_and_semicolon_split() -> None:
    assert build_corpus.split_dtcs("P0171, P0174;P0300") == ["P0171", "P0174", "P0300"]


def test_blank_family_is_not_kept() -> None:
    meta = build_corpus.classify_case({"case_id": "X-EMPTY", "expected_top_fault_family": "", "dtcs": ""}, None, {})
    assert meta.disposition != "keep"


def test_blank_family_invalid_input_case_is_not_dropped_by_scope_rule() -> None:
    row = {"case_id": "case_011", "expected_top_fault_family": "", "expected_top_fault": "invalid_input", "dtcs": "GARBAGE"}
    meta = build_corpus.classify_case(row, None, {})
    assert "not in petrol v1 scope" not in meta.rationale
    assert meta.dtcs == ["GARBAGE"]
