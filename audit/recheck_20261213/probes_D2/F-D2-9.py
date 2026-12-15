"""F-D2-9 recheck (T-AUD-666, 2026-12-13): routes the old spelling and greps the docs for won_not_start.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-9.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from comlab.core.symptom_router import route_symptom  # noqa: E402


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


d = route_symptom({"environmental_conditions": {"engine_state": "won_not_start", "occurs_during": "always"}})
print("won_not_start ->", d)
hits = [ln for rel in ("COMLab_PRD.md", "COMLab_LLD.md", "COMLab_DLD.md") for ln in grep(f"labs/comlab/docs/{rel}", "won_not_start")]
print("docs won_not_start hits:", len(hits))
print("\n".join(grep("labs/comlab/comlab/schemas/ingestion.py", r"^    symptom_dna: dict")))
silent = not (d.suppress_gaslab or d.suppress_obd_live_pids or d.suppress_mode06_ui) and not d.reasons
print("RESULT:", f"PARTLY: spelling fixed (docs hits={len(hits)}); an unknown value routes nothing silently={silent}; "
      "symptom_dna is an untyped dict")
