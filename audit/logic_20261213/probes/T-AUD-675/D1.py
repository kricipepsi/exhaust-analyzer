"""Probe D1: a permanent ($0A) DTC yields no routing tag; only confirmed ($03) codes are routed."""

from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/dtclab", "labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from wired.composition import _run_dtclab  # noqa: E402


def era3_014_dtc() -> dict:
    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era3_014.json").read_text(encoding="utf-8")
    )
    return trace["stages"]["S1"]["output"]["raw_inputs"]["dtc"]


def main() -> int:
    dtc = era3_014_dtc()
    dtc["raw_dtcs"] = {"$0A": ["P0171"]}
    perm = _run_dtclab(dtc, {}).routing_tags
    dtc["raw_dtcs"] = {"$03": ["P0171"]}
    conf = _run_dtclab(dtc, {}).routing_tags
    perm_v = [str(getattr(t, "value", t)) for t in perm]
    conf_v = [str(getattr(t, "value", t)) for t in conf]
    if not perm_v and conf_v:
        print(f"REPRO D1 permanent P0171 routing_tags={perm_v} vs {conf_v} as for confirmed P0171 "
              "(wiki 01_dtc_state_lifecycle.md 'Routing implication': PERMANENT is higher-confidence than CONFIRMED; "
              "DTC_CONFIDENCE_WEIGHTS permanent=confirmed=1.0)")
        return 0
    print(f"NOREPRO D1 permanent={perm_v} confirmed={conf_v}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
