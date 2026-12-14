"""Probe D4: historical_fault_context is classified from the freeze frame even when no DTC is stored."""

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
    dtc.pop("raw_dtcs", None)  # MIL on, freeze frame entered, no code: build_diagnose_payload still emits "dtc"
    out = _run_dtclab(dtc, {})
    ctx = str(getattr(out.historical_fault_context, "value", out.historical_fault_context))
    codes = out.confirmed_dtcs + out.pending_dtcs + out.permanent_dtcs
    if not codes and ctx != "UNKNOWN":
        print(f"REPRO D4 no DTC stored, historical_fault_context={ctx} vs UNKNOWN "
              "(payload.py:62 / wiki 00_INDEX.md:171: context 'at DTC storage moment')")
        return 0
    print(f"NOREPRO D4 codes={codes} ctx={ctx}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
