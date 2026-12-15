"""T-AUD-722 (F-D2-25): enforce GASLab KR2 import isolation (PRD_GASLab.md:59).

Parses every ``.py`` file under ``labs/gaslab/gaslab/`` with ``ast`` and fails
if any module imports another lab or app package.
"""

from __future__ import annotations

import ast
from pathlib import Path

FORBIDDEN_PACKAGES: frozenset[str] = frozenset(
    {
        "comlab",
        "dtclab",
        "obdlab",
        "vinlab",
        "dnalab",
        "symptomlab",
        "wired",
        "ui",
    }
)

GASLAB_PKG_DIR: Path = Path(__file__).resolve().parents[2] / "gaslab"


def find_forbidden_imports(source: str, label: str = "<string>") -> list[str]:
    """Return formatted violation strings for forbidden top-level imports in *source*."""
    tree = ast.parse(source, filename=label)
    violations: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules = [node.module]
        else:
            continue
        for mod in modules:
            top = mod.split(".", 1)[0]
            if top in FORBIDDEN_PACKAGES:
                violations.append(f"{label}:{node.lineno} imports forbidden package {mod!r}")
    return violations


def test_gaslab_package_has_no_cross_lab_or_app_imports() -> None:
    """KR2: zero cross-lab or app Python imports under labs/gaslab/gaslab/."""
    py_files = sorted(GASLAB_PKG_DIR.rglob("*.py"))
    assert py_files, f"No .py files found under {GASLAB_PKG_DIR}"

    violations: list[str] = []
    for path in py_files:
        rel = path.relative_to(GASLAB_PKG_DIR.parent).as_posix()
        source = path.read_text(encoding="utf-8")
        violations.extend(find_forbidden_imports(source, label=rel))

    assert not violations, "Cross-lab/app import isolation violations:\n" + "\n".join(violations)


def test_detector_catches_forbidden_import() -> None:
    """Negative case: prove the AST isolation detector catches ``import comlab``."""
    hits = find_forbidden_imports("import comlab\n", label="<inline>")
    assert len(hits) == 1
    assert "comlab" in hits[0]

    from_hits = find_forbidden_imports("from obdlab.contracts import Foo\n", label="<inline>")
    assert len(from_hits) == 1
    assert "obdlab.contracts" in from_hits[0]
