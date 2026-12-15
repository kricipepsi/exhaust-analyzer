"""F-D2-24 recheck (T-AUD-666, 2026-12-13): re-runs test_d2g_hct_not_dna_gated (behaviour) and checks the docs state the gate.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-24.py (read-only; prints one RESULT line)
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
    mod.test_d2g_hct_not_dna_gated()
    ungated = True
except AssertionError:
    ungated = False
docs = (grep("labs/gaslab/docs/GAS_VOCABULARY.md", r"`HIGH_COMBUSTION_TEMP` \|")
        + grep("labs/gaslab/docs/HLD_GASLab.md", r"`HIGH_COMBUSTION_TEMP` has no `dna_gate`"))
print("\n".join(docs))
documented = len(docs) == 2 and "egr_equipped" in docs[0]
print("RESULT:", "defect gone: the EGR edge on HCT is documented in GAS_VOCABULARY and HLD" if (not ungated and documented)
      else "defect reproduces")
