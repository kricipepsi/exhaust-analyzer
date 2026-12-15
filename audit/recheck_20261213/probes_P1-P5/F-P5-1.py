"""T-AUD-668 F-P5-1: how does apps/wired name its first-party dependencies (bare name vs direct reference)?"""
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
deps = tomllib.loads((REPO / "apps/wired/pyproject.toml").read_text(encoding="utf-8"))["project"]["dependencies"]
bare = [d for d in deps if "@" not in d]
old = [d for d in deps if d in {"comlab", "dnalab", "dtclab", "gaslab", "obdlab", "vinlab", "symptomlab", "wired"}]
print(f"wired deps {deps}; bare (no direct reference) {len(bare)}/{len(deps)}; old PyPI-taken names {old}")
