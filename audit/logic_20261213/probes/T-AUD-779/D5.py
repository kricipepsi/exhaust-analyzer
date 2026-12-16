"""Probe D5 (T-AUD-779): ObdEmissionsView has no reader; its docstring says the composition uses it."""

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


DEFS = {"labs/obdlab/obdlab/schemas/dna_view.py", "labs/obdlab/obdlab/schemas/__init__.py"}


def main() -> int:
    if str(ROOT / "labs/obdlab") not in sys.path:
        sys.path.insert(0, str(ROOT / "labs/obdlab"))
    # Re-cut by Cowork (T-AUD-914): "no declaration" is the area row's other accepted fix.
    import obdlab.schemas.dna_view as dv
    if not hasattr(dv, "ObdEmissionsView"):
        print("NOREPRO D5 ObdEmissionsView is no longer declared")
        return 1
    ObdEmissionsView = dv.ObdEmissionsView

    hits = references("ObdEmissionsView", DEFS)
    if not hits and "used by composition" in (ObdEmissionsView.__doc__ or ""):
        print(
            "REPRO D5 ObdEmissionsView: 0 references outside its definition and re-export, docstring says "
            "'used by composition' vs a reader in apps/wired/wired/composition.py (anti-orphan rule)"
        )
        return 0
    print(f"NOREPRO D5 references={hits}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
