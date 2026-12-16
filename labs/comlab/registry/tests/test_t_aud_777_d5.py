"""T-AUD-777 D5: build_corpus has no producer for the "relabel" disposition, so the Literal does not carry it."""

from __future__ import annotations

import importlib.util
import sys
import typing
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "tools" / "build_corpus.py"
_spec = importlib.util.spec_from_file_location("t_aud_777_d5_build_corpus_test", _SRC)
assert _spec is not None and _spec.loader is not None
build_corpus = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = build_corpus  # pydantic resolves CaseMeta's annotations through the module
_spec.loader.exec_module(build_corpus)


def test_relabel_not_a_disposition() -> None:
    assert "relabel" not in typing.get_args(build_corpus.Disposition)


def test_relabel_count_field_kept() -> None:
    # The tracked corpus_meta.json carries relabel_count; the script cannot regenerate it (T-AUD-777 D6).
    assert "relabel_count" in build_corpus.CorpusMeta.model_fields
    assert "relabel_to" in build_corpus.CaseMeta.model_fields
