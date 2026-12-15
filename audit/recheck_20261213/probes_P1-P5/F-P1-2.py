"""T-AUD-668 F-P1-2 / F-P5-6: does the [tracing] extra named by COMLab's tracer hint exist in any manifest?"""
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
tracer = REPO / "labs/comlab/comlab/observability/_tracer.py"
hint = [f"_tracer.py:{i}" for i, ln in enumerate(tracer.read_text(encoding="utf-8").splitlines(), 1) if "[tracing]" in ln]
extras = {}
for pp in [*REPO.glob("labs/*/pyproject.toml"), REPO / "apps/wired/pyproject.toml"]:
    extras[pp.parent.name] = sorted(tomllib.loads(pp.read_text(encoding="utf-8"))["project"].get("optional-dependencies", {}))
otel = [k for k, v in extras.items() if "tracing" in v]
print(f"hint at {hint}; comlab extras {extras['comlab']}; manifests with a tracing extra: {otel}")
