"""Probe D15 (T-AUD-672): _non_starter_gate uses getattr only and silently ignores dict-shaped routing_directive."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import NON_STARTER_NO_RULE_CODE, route_case  # noqa: E402


def main() -> int:
    payload = {
        "routing_directive": {"suppress_gaslab": True},
        "gas_lab_output": {
            "chemical_state": "LEAN_MIXTURE",
            "sample_validity": "VALID",
            "gas_hc": 80,
            "gas_co": 0.1,
            "gas_co2": 13.0,
            "gas_o2": 2.0,
            "gas_nox": 100,
        },
    }
    out = route_case(payload)
    verdict = out["diagnostic_verdict"]
    if verdict["fault_family"] != "non_starter" and verdict["fault_code"] != NON_STARTER_NO_RULE_CODE:
        print(
            f"REPRO D15 fault_code={verdict['fault_code']}({verdict['fault_family']}) "
            f"vs {NON_STARTER_NO_RULE_CODE}(non_starter) when routing_directive is a dict"
        )
        return 0
    print("NOREPRO D15")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
