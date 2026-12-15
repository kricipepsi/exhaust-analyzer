"""Probe D7 (T-AUD-779): DTCLab DTCSeverityClass has no reader in DTCLab or downstream."""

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


DEFS = {
    "labs/dtclab/dtclab/schemas/vocabulary.py",
    "labs/comlab/comlab/schemas/vocabulary.py",
    "labs/comlab/comlab/schemas/__init__.py",
}


def main() -> int:
    hits = references("DTCSeverityClass", DEFS)
    # Re-cut by Cowork (T-AUD-916): the area row also accepts a 'reserved' note in the DTCState form.
    if str(ROOT / "labs/dtclab") not in sys.path:
        sys.path.insert(0, str(ROOT / "labs/dtclab"))
    from dtclab.schemas.vocabulary import DTCSeverityClass
    if "reserved contract surface" in (DTCSeverityClass.__doc__ or ""):
        print("NOREPRO D7 DTCSeverityClass carries the reserved-surface note")
        return 1
    if not hits:
        print(
            "REPRO D7 DTCSeverityClass: 0 references outside its two declarations and the COMLab re-export "
            "vs a reader, or a 'reserved' note as DTCState carries (dtclab/schemas/vocabulary.py:54-62)"
        )
        return 0
    print(f"NOREPRO D7 references={hits}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
