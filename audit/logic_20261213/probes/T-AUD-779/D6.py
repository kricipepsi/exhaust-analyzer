"""Probe D6 (T-AUD-779): GASLab contract enums LambdaBand, GasBehavior and CatalystStatus have no reader."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def references(name: str, allowed: set[str]) -> list[str]:
    """Return ``path:line`` of every word match of ``name`` in labs/ and apps/ production .py files not in ``allowed``."""
    word = re.compile(rf"\b{re.escape(name)}\b")
    hits = []
    for top in ("labs", "apps"):
        for p in sorted((ROOT / top).rglob("*.py")):
            rel = p.relative_to(ROOT).as_posix()
            parts = set(p.relative_to(ROOT).parts)
            if parts & {"tests", "__pycache__", "archive", "audit_tasks"} or p.name.startswith("test_") or rel in allowed:
                continue
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if word.search(line):
                    hits.append(f"{rel}:{n}")
    return hits


DEFS = {"labs/gaslab/gaslab/contracts.py", "labs/gaslab/gaslab/__init__.py"}
NAMES = ("LambdaBand", "GasBehavior", "CatalystStatus")


def main() -> int:
    found = {n: references(n, DEFS) for n in NAMES}
    dead = [n for n, hits in found.items() if not hits]
    # Re-cut by Cowork (T-AUD-915): a 'reserved contract surface' note is the area row's other accepted fix.
    if str(ROOT / "labs/gaslab") not in sys.path:
        sys.path.insert(0, str(ROOT / "labs/gaslab"))
    import gaslab.contracts as gc
    dead = [n for n in dead if "reserved contract surface" not in (getattr(gc, n).__doc__ or "")]
    if dead:
        print(
            f"REPRO D6 {dead}: 0 references outside gaslab/contracts.py and gaslab/__init__.py "
            "vs a reader for each declared contract enum (anti-orphan rule)"
        )
        return 0
    print(f"NOREPRO D6 references={found}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
