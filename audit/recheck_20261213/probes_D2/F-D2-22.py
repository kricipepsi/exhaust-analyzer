"""F-D2-22 recheck (T-AUD-666, 2026-12-13): re-runs test_d2g_confidence_shrinks_scope_per_vocab_invariant_7 and greps
the wiki, the vocabulary and the ADR.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-22.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


spec = importlib.util.spec_from_file_location("d2g", ROOT / "audit/scratch/D2/test_d2_gaslab_probes.py")
if spec is None or spec.loader is None:
    raise ImportError("report probe module not found under audit/scratch/D2")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    mod.test_d2g_confidence_shrinks_scope_per_vocab_invariant_7()
    ok = True
except AssertionError:
    ok = False
print("\n".join(grep("labs/gaslab/docs/ADR_GASLab.md", r"strictly and unconditionally")))
print("\n".join(grep("labs/gaslab/docs/GAS_VOCABULARY.md", r"gated values fall out|Confidence does not shrink")))
print("\n".join(grep("labs/gaslab/wiki/10_limited_scope_confidence.md", r"GDI_HPFP_INTERNAL_SEAL_LEAK`.*✗")))
print("RESULT:", "defect gone" if ok else
      "defect reproduces: the GDI gate ignores confidence; wiki 10 and GAS_VOCABULARY:178 still shrink scope")
