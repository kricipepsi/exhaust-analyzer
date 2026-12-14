"""Probe D1: build_corpus.classify_case splits the corpus `dtcs` cell on ',' only; the corpus separates codes with '|'."""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "labs/comlab/registry/tools/build_corpus.py"
# labs/dtclab/dtclab/schemas/vocabulary.py:109 DTC_REGEX
DTC_RE = re.compile(r"^[BCPU][0-3][0-9A-F]{3}$")


def main() -> int:
    spec = importlib.util.spec_from_file_location("t_aud_777_build_corpus", SRC)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {SRC}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # pydantic resolves the postponed annotations through sys.modules
    spec.loader.exec_module(mod)
    # case_018 in labs/comlab/registry/corpus_curated.csv carries dtcs 'P0171|P0300'
    row = {"case_id": "case_018", "expected_top_fault_family": "misfire", "dtcs": "P0171|P0300"}
    meta = mod.classify_case(row, None, {})
    expected = ["P0171", "P0300"]
    if meta.dtcs != expected and not all(DTC_RE.match(d) for d in meta.dtcs):
        print(f"REPRO D1 dtcs={meta.dtcs} vs {expected} (each a DTC_REGEX code)")
        return 0
    print("NOREPRO D1")
    return 1


if __name__ == "__main__":
    sys.exit(main())
