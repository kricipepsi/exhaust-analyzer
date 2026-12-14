"""Probe D14: cold_start_mode flag is emitted to UI notice but never read by FaultAtlasRouter."""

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

from ui_payload import routing_notices  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    router_src = (ROOT / "labs/comlab/comlab/core/fault_atlas_router.py").read_text(encoding="utf-8")
    shim_src = (ROOT / "labs/comlab/registry/integration_shim.py").read_text(encoding="utf-8")
    read_in_routing = (
        ".cold_start_mode" in router_src
        or ".cold_start_mode" in shim_src
        or 'getattr(payload.get("routing_directive"), "cold_start_mode"' in shim_src
    )

    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era1_005.json").read_text(encoding="utf-8")
    )
    raw_always = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw_cold = copy.deepcopy(raw_always)
    raw_cold["triage"]["occurs_during"] = "cold_only"

    res_always = diagnose(raw_always)
    res_cold = diagnose(raw_cold)
    notices = routing_notices(res_cold.execution_meta.lab_routing_directive)
    claims_downweight = any("down-weighted" in n for n in notices)

    if (
        res_cold.execution_meta.lab_routing_directive.cold_start_mode is True
        and claims_downweight
        and not read_in_routing
        and res_always.diagnostic_verdict == res_cold.diagnostic_verdict
    ):
        print(
            "REPRO D14 cold_start_mode=True UI claims warm-only rules down-weighted, "
            "but read_in_routing=False and verdicts are identical vs cold_start_mode consumed or notice corrected"
        )
        return 0
    print(f"NOREPRO D14 read_in_routing={read_in_routing}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
