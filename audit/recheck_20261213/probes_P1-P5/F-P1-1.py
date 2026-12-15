"""T-AUD-668 F-P1-1 / F-P5-4: does dnalab's manifest declare every sibling lab its package imports?"""
import ast
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
LABS = {"comlab", "dtclab", "gaslab", "obdlab", "symptomlab", "vinlab"}
deps = tomllib.loads((REPO / "labs/dnalab/pyproject.toml").read_text(encoding="utf-8"))["project"].get("dependencies", [])
imported = set()
for f in (REPO / "labs/dnalab/dnalab").rglob("*.py"):
    for n in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
        mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""] if isinstance(n, ast.ImportFrom) and not n.level else []
        imported |= {m.split(".")[0] for m in mods} & LABS
missing = sorted(lab for lab in imported if f"fourdapp-{lab}" not in deps and lab not in deps)
print(f"dnalab imports {sorted(imported)}; declares {deps}; undeclared {missing}")
