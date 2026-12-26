"""T-AUD-1010 (T-AUD-1009 ruling): NEW-overheating-03 drops P0117. T-AUD-1318 deleted OV-003."""

from __future__ import annotations

import json
import pathlib

REGISTRY_DIR = pathlib.Path(__file__).resolve().parent.parent
CORPUS_META_FILE = REGISTRY_DIR / "corpus_meta.json"


def test_new_overheating_03_corpus_meta_has_no_p0117() -> None:
    """Decisive: NEW-overheating-03 in corpus_meta.json has no P0117 in dtcs."""
    meta = json.loads(CORPUS_META_FILE.read_text(encoding="utf-8"))
    cases = meta["cases"] if isinstance(meta, dict) and "cases" in meta else meta
    matches = [c for c in cases if c.get("case_id") == "NEW-overheating-03"]
    assert len(matches) == 1, f"Expected 1 NEW-overheating-03 entry, got {len(matches)}"
    dtcs = matches[0].get("dtcs", [])
    assert "P0117" not in dtcs, f"NEW-overheating-03 still lists P0117 in dtcs: {dtcs}"
