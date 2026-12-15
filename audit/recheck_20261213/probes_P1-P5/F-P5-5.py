"""T-AUD-668 F-P5-5: COMLab's requires-python vs a 3.11-only stdlib name it imports (no 3.10 interpreter on this host)."""
import ast
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
rp = tomllib.loads((REPO / "labs/comlab/pyproject.toml").read_text(encoding="utf-8"))["project"]["requires-python"]
NEW_311 = {("enum", "StrEnum"), ("typing", "Self"), ("datetime", "UTC")}
hits = []
for f in sorted((REPO / "labs/comlab").glob("[cr]*/**/*.py")):
    if "tests" in f.parts:
        continue
    for n in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
        if isinstance(n, ast.ImportFrom) and any((n.module, a.name) in NEW_311 for a in n.names):
            hits.append(f"{f.relative_to(REPO).as_posix()}:{n.lineno}")
print(f"requires-python {rp!r}; 3.11+ stdlib imports in shipped comlab/registry code: {len(hits)} e.g. {hits[:3]}")
