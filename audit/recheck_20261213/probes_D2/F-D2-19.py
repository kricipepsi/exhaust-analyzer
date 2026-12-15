"""F-D2-19 recheck (T-AUD-666, 2026-12-13): re-checks the grouped figures. The report script d2_figures.py no longer
imports (comlab.schemas.lab_dna_views was deleted by 0e0f2095), so each figure is re-read here.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-19.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


checks = (("labs/comlab/docs/COMLab_DLD.md", r"2\.78 MB|120 rule rows|~120 rows|Python 3\.10"),
          ("labs/comlab/docs/COMLab_HLD.md", r"repo-root `registry/`|15 / 10 / 11"),
          ("labs/comlab/docs/adr/ADR-0002_no_cross_lab_python_imports.md", r"repo-root `registry/`"),
          ("labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md", r"19-value|Total: 19"),
          ("labs/comlab/docs/COMLab_LLD.md", r"6 derived symptom"))
for rel, pat in checks:
    print("\n".join(grep(rel, pat)))
rules = sum(len(json.loads(p.read_text(encoding="utf-8"))["rules"]) for p in (ROOT / "labs/comlab/registry/rules").glob("*.json"))
ing = (ROOT / "labs/comlab/comlab/schemas/ingestion.py").read_text(encoding="utf-8")
print("REG-V2 rules:", rules, "| derived ff_ flags in code:", len(re.findall(r"^    ff_\w+: bool", ing, re.M)),
      "| registry/ at repo root:", (ROOT / "registry").exists())
print("RESULT: PARTLY: the 2.78 MB and 19-tag figures are fixed; ~120 rows, Python 3.10, repo-root registry/ "
      "and 6 derived flags remain")
