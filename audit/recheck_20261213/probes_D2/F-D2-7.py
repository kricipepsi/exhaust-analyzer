"""F-D2-7 recheck (T-AUD-666, 2026-12-13): re-runs test_d2_abort_shape_per_hld and checks the docs.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-7.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import importlib.util
import re
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


sys.modules.setdefault("comlab.projection", types.SimpleNamespace(project=None))  # pyright: ignore[reportArgumentType]  # deleted by 0e0f2095; unused here
spec = importlib.util.spec_from_file_location("d2", ROOT / "audit/scratch/D2/test_d2_probes.py")
if spec is None or spec.loader is None:
    raise ImportError("report probe module not found under audit/scratch/D2")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    mod.test_d2_abort_shape_per_hld()
    ok = True
except AssertionError:
    ok = False
print("\n".join(grep("labs/comlab/docs/COMLab_PRD.md", r"there is no `error` block|`OPTIMAL_HEALTH` .{0,4}green")))
print("\n".join(grep("labs/comlab/comlab/core/lab_pipeline_aggregator.py", r'severity_level="OPTIMAL_HEALTH"')))
print("RESULT:", "defect gone" if ok else
      "PARTLY: the missing error shape is now documented; an abort is still emitted with severity OPTIMAL_HEALTH")
