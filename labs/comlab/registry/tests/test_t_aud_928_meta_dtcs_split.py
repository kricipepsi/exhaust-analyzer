"""T-AUD-928: no corpus_meta.json dtcs entry joins several codes with a pipe; each equals build_corpus.split_dtcs of its CSV cell."""

from __future__ import annotations

import csv
import importlib.util
import json
import sys
from pathlib import Path

_REG = Path(__file__).resolve().parents[1]
_SRC = _REG / "tools" / "build_corpus.py"
_spec = importlib.util.spec_from_file_location("t_aud_928_build_corpus", _SRC)
assert _spec is not None and _spec.loader is not None
build_corpus = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = build_corpus
_spec.loader.exec_module(build_corpus)

_META = json.loads((_REG / "corpus_meta.json").read_text(encoding="utf-8"))
with (_REG / "corpus_curated.csv").open(encoding="utf-8", newline="") as fh:
    _CSV = {row["case_id"]: row for row in csv.DictReader(fh)}


def test_no_pipe_in_meta_dtcs() -> None:
    assert [c["case_id"] for c in _META["cases"] if any("|" in d for d in c["dtcs"])] == []


def test_split_cases_match_split_dtcs() -> None:
    meta = {c["case_id"]: c["dtcs"] for c in _META["cases"]}
    for cid in ("case_018", "case_047", "case_048", "case_050"):
        assert meta[cid] == build_corpus.split_dtcs(_CSV[cid]["dtcs"])
        assert len(meta[cid]) == 2
