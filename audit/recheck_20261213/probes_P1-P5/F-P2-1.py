"""T-AUD-668 F-P2-1 / F-P3-1: is each shipped test directory collected by a configured suite
(audit/tools/baseline.sh PKGS x that package's pytest testpaths)?"""
import re
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
pkgs = re.search(r'^PKGS="([^"]+)"', (REPO / "audit/tools/baseline.sh").read_text(encoding="utf-8"), re.M)[1].split()
collected = []
for p in pkgs:
    pp = REPO / p / "pyproject.toml"
    tp = tomllib.loads(pp.read_text(encoding="utf-8")).get("tool", {}).get("pytest", {}).get("ini_options", {}).get("testpaths", ["."]) if pp.exists() else ["."]
    collected += [(REPO / p / t).resolve() for t in tp]
for d in ("labs/comlab/registry/tests", "apps/ui/tests", "apps/wired/v7/tests"):
    path = (REPO / d).resolve()
    hit = [c for c in collected if path == c or c in path.parents]
    print(f"{d}: {len(list(path.glob('test_*.py')))} test files; collected by baseline: {bool(hit)}")
print(f"baseline PKGS {pkgs}")
