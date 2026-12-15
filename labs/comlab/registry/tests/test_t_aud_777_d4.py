"""T-AUD-777 D4: synthesized NEW- placeholder rows carry no named-fault expectation and no confidence bounds."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_SRC = Path(__file__).resolve().parents[1] / "tools" / "build_corpus.py"
_spec = importlib.util.spec_from_file_location("t_aud_777_d4_build_corpus_test", _SRC)
assert _spec is not None and _spec.loader is not None
build_corpus = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = build_corpus  # pydantic resolves CaseMeta's annotations through the module
_spec.loader.exec_module(build_corpus)

_MEASURED = ("hc", "co", "co2", "o2", "lambda_analyser", "stft_b1", "ltft_b1", "rpm", "dtcs")
_EXPECTATION = ("expected_state", "expected_confidence_min", "expected_confidence_max")


@pytest.fixture
def new_rows(monkeypatch: pytest.MonkeyPatch) -> list[dict]:
    # main() sets MASTER_CSV_COLUMNS from the master CSV header; the probe sets these columns of corpus_curated.csv.
    columns = ["case_id", "expected_top_fault_family", "description", *_MEASURED, *_EXPECTATION]
    monkeypatch.setattr(build_corpus, "MASTER_CSV_COLUMNS", columns)
    return build_corpus.synthesize_new_cases()


def test_placeholder_rows_have_no_expectation(new_rows: list[dict]) -> None:
    blank_input = [r for r in new_rows if not any(r.get(c) for c in _MEASURED)]
    assert len(blank_input) == len(new_rows) == 11
    for row in blank_input:
        assert {k: row[k] for k in _EXPECTATION} == dict.fromkeys(_EXPECTATION, ""), row["case_id"]


def test_placeholder_identity_unchanged(new_rows: list[dict]) -> None:
    expected_ids = [
        f"NEW-{fam['family']}-{i + 1:02d}" for fam in build_corpus.NEW_FAMILIES for i in range(fam["count"])
    ]
    assert [r["case_id"] for r in new_rows] == expected_ids
    for row in new_rows:
        family = row["case_id"].removeprefix("NEW-").rsplit("-", 1)[0]
        assert row["expected_top_fault_family"] == family
        assert row["description"].startswith("[PLACEHOLDER] ")
