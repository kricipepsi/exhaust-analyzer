"""Probe D1: DeltaEngine.compute_delta_signature is never called on a diagnose() session (enable_delta_v2 off)."""

from __future__ import annotations

import copy
import json
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from comlab.analytics.delta_engine import DeltaEngine  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    calls: list[int] = []
    original = DeltaEngine.compute_delta_signature

    def spy(request):  # type: ignore[no-untyped-def]
        calls.append(1)
        return original(request)

    DeltaEngine.compute_delta_signature = staticmethod(spy)  # type: ignore[method-assign]
    try:
        for case in ("era1_002", "era1_005", "era3_014"):
            trace = json.loads(
                (ROOT / f"audit/logic_20261213/traces/{case}.json").read_text(encoding="utf-8")
            )
            diagnose(copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"]))
    finally:
        DeltaEngine.compute_delta_signature = staticmethod(original)  # type: ignore[method-assign]

    if not calls:
        print(
            "REPRO D1 compute_delta_signature calls=0 over 3 diagnose() sessions "
            "vs >=1 (delta_engine.py:11-13: the signature is read by FaultAtlasRouter.route())"
        )
        return 0
    print(f"NOREPRO D1 compute_delta_signature calls={len(calls)}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
