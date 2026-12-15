"""F-C6-11 recheck: SymptomLab docs and docstring state the 21-pair catalog.

The October probe reads the files with the locale codec (cp1252 here) and dies on UTF-8;
this copy reads UTF-8 and applies the same regex.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import c6_lib  # noqa: E402,F401  (sys.path for the labs)
from symptomlab import _DEFAULT_ALLOWED_PATH, _get_validator  # noqa: E402

hits = []
for p in sorted((ROOT / "labs/symptomlab").glob("docs/*.md")) + [ROOT / "labs/symptomlab/symptomlab/models.py"]:
    for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"\b18\b.*(combination|pair|allowed)|(combination|pair|allowed).*\b18\b", ln):
            hits.append(f"{p.relative_to(ROOT).as_posix()}:{i}")
n = len(_get_validator(_DEFAULT_ALLOWED_PATH)._allowed)
non_adr = [h for h in hits if "ADR_SymptomLab.md" not in h]
print(f"catalog pairs={n}; lines saying 18 pairs: {len(hits)} (outside the ADR history: {len(non_adr)}) {non_adr}")
