"""Probe D4: synthesized NEW- placeholder rows carry no measurement yet expect a named fault at 0.65-0.90."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "labs/comlab/registry/tools/build_corpus.py"
MEASURED = ("hc", "co", "co2", "o2", "lambda_analyser", "stft_b1", "ltft_b1", "rpm", "dtcs")


def main() -> int:
    spec = importlib.util.spec_from_file_location("t_aud_777_build_corpus", SRC)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {SRC}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # pydantic resolves the postponed annotations through sys.modules
    spec.loader.exec_module(mod)
    # main() sets MASTER_CSV_COLUMNS from the master CSV header; these are its columns in corpus_curated.csv.
    setattr(mod, "MASTER_CSV_COLUMNS", ["case_id", "expected_top_fault_family", "description", *MEASURED,  # noqa: B010
                                        "expected_state", "expected_confidence_min", "expected_confidence_max"])
    rows = mod.synthesize_new_cases()
    bad = [r["case_id"] for r in rows
           if not any(r.get(c) for c in MEASURED) and r["expected_state"] == "named_fault"]
    if bad:
        r = rows[0]
        print(f"REPRO D4 {len(bad)}/{len(rows)} rows with no measurement expect "
              f"state={r['expected_state']!r} conf={r['expected_confidence_min']}-{r['expected_confidence_max']} "
              f"vs no named-fault expectation on blank inputs")
        return 0
    print("NOREPRO D4")
    return 1


if __name__ == "__main__":
    sys.exit(main())
