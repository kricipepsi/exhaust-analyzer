"""F-D3-3 recheck (T-AUD-667): the vault-live ledger offered GRAPH-TRUST and T-VLIVE-3c (done elsewhere) as `pending`;
CLAUDE.md routed vault-live with "pilot T-VLIVE-1 runnable now".
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-3.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("pending status cell (column 3)", "apps/vault/VAULT_LIVE_PROGRESS.md", r"^\| [^|]+ \| [^|]+ \| \**pending\** \|"),
    ("GRAPH-TRUST row", "apps/vault/VAULT_LIVE_PROGRESS.md", r"^\| GRAPH-TRUST \|"),
    ("T-VLIVE-3c row", "apps/vault/VAULT_LIVE_PROGRESS.md", r"^\| T-VLIVE-3c \|"),
    ("router claim", "CLAUDE.md", r"pilot `T-VLIVE-1` runnable now"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[-140:]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
