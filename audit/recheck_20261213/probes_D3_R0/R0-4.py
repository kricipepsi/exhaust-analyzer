"""R0-4 recheck: run apps/wired/tests/test_tracing.py as if opentelemetry were not installed (clean env from
requirements.txt). A meta-path finder hides every opentelemetry* module, so imports fail as on a clean venv.
Usage (repo root): PYTHONDONTWRITEBYTECODE=1 python -B audit/recheck_20261213/probes_D3_R0/R0-4.py"""
from __future__ import annotations

import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]


class HideOtel:
    def find_spec(self, name, path=None, target=None):  # noqa: ANN001, ANN201
        if name == "opentelemetry" or name.startswith("opentelemetry."):
            raise ModuleNotFoundError(f"No module named {name!r}", name=name)
        return None


for m in [m for m in sys.modules if m.startswith("opentelemetry")]:
    del sys.modules[m]
sys.meta_path.insert(0, HideOtel())
req = (ROOT / "requirements.txt").read_text(encoding="utf-8")
print("requirements.txt names opentelemetry:", bool(re.search(r"opentelemetry", req, re.I)))
import pytest  # noqa: E402

os.chdir(ROOT / "apps/wired")
sys.exit(pytest.main(["-q", "-p", "no:cacheprovider", "tests/test_tracing.py"]))
