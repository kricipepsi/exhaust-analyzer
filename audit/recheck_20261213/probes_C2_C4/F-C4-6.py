"""F-C4-6: gas.lambda_2500 is collected by the UI but dropped by the composition."""
from __future__ import annotations

import copy
import json

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "labs/comlab"), str(ROOT / "apps/wired")]  # the apps/wired pytest pythonpath


import wired.composition as wc  # noqa: E402
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator  # noqa: E402

cap: dict = {}
orig = LabPipelineAggregator.process


def spy(self, req, *a, **k):
    cap["req"] = req
    return orig(self, req, *a, **k)


LabPipelineAggregator.process = spy
ri = json.loads((ROOT / "apps/wired/tests/fixtures/oil_cases/MW-002.json").read_text())
dumps = []
for lam in (None, 0.80, 1.30):
    r = copy.deepcopy(ri)
    if lam is not None:
        r["gas"]["lambda_2500"] = lam
    wc.diagnose(r)
    dumps.append(cap["req"].model_dump(mode="json", exclude={"metadata": {"session_id"}}))


def diff(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            yield from diff(a.get(k), b.get(k), f"{path}.{k}")
    elif a != b:
        yield f"{path}: {str(a)[:80]!r} -> {str(b)[:80]!r}"


print("absent vs 0.80 differing paths:", list(diff(dumps[0], dumps[1]))[:6])
print("0.80 vs 1.30 identical:", dumps[1] == dumps[2])
ui = (ROOT / "apps/ui").rglob("*.py")
print("lambda_2500 in apps/ui/*.py:", sum("lambda_2500" in p.read_text(encoding="utf-8") for p in ui))
