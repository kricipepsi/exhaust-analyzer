"""Probe D6: build_corpus input paths do not exist in the repo, so main() cannot re-run (docstring: idempotent)."""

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
    missing = [p.relative_to(ROOT).as_posix() for p in (mod.MASTER_CSV, mod.BLUEPRINT) if not p.is_file()]
    if missing:
        print(f"REPRO D6 missing inputs {missing} vs both inputs present for a re-run")
        return 0
    print("NOREPRO D6")
    return 1


if __name__ == "__main__":
    sys.exit(main())
