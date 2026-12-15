"""F-D3-17 recheck (T-AUD-667): ROADMAP and DECISIONS named `docs/GASLab/wikiNEW/` (absent) as the canonical wiki,
against AGENTS rule 2 (`labs/<lab>/wiki/`).
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-17.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("old ROADMAP", "ROADMAP.md", r"GASLab → `docs/GASLab/wikiNEW/`"),
    ("old DECISIONS", "DECISIONS.md", r"Unchanged — link in place"),
    ("new ROADMAP", "ROADMAP.md", r"v2 wiki is canonical.*labs/<lab>/wiki/"),
    ("new DECISIONS", "DECISIONS.md", r"Superseded \(audit F-D3-17"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
print("docs/GASLab/wikiNEW exists:", (ROOT / "docs/GASLab/wikiNEW").exists(), "| labs/gaslab/wiki exists:",
      (ROOT / "labs/gaslab/wiki").exists())
