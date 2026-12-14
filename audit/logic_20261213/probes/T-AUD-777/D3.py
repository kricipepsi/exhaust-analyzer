"""Probe D3: classify_case keeps a case with an empty family as a 'core diagnostic case' (scope check skipped)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "labs/comlab/registry/tools/build_corpus.py"


def main() -> int:
    spec = importlib.util.spec_from_file_location("t_aud_777_build_corpus", SRC)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {SRC}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # pydantic resolves the postponed annotations through sys.modules
    spec.loader.exec_module(mod)
    row = {"case_id": "X-EMPTY", "expected_top_fault_family": "", "dtcs": ""}
    meta = mod.classify_case(row, None, {})
    in_scope = meta.expected_top_fault_family in mod.PETROL_V1_FAMILIES | mod.NEW_FAMILY_NAMES
    if meta.disposition == "keep" and not in_scope:
        print(f"REPRO D3 disposition={meta.disposition!r} rationale={meta.rationale!r} "
              f"vs a non-keep disposition for a family outside PETROL_V1_FAMILIES")
        return 0
    print("NOREPRO D3")
    return 1


if __name__ == "__main__":
    sys.exit(main())
