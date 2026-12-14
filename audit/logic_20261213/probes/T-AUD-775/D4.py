"""Probe D4 (T-AUD-775): CT-006 description gates on VVT DTCs P0011-P0024; its GATING row skips P0015-P0020."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import route_case_with_diagnostics  # noqa: E402


def _fires(code: str) -> bool:
    _out, diag = route_case_with_diagnostics(
        {
            "gas_lab_output": {"chemical_state": "TIMING_RETARDED", "sample_validity": "VALID"},
            "dtc_lab_output": {"confirmed_dtcs": [code]},
        }
    )
    return any(r["rule_id"] == "CT-006" for r in diag["scored_rules"])


def main() -> int:
    gap = [f"P00{n}" for n in range(15, 21)]
    dead = [c for c in gap if not _fires(c)]
    if _fires("P0014") and _fires("P0021") and dead == gap:
        print(f"REPRO D4 CT-006 fires on P0014/P0021, not on {dead} vs fires on P0011-P0024")
        return 0
    print("NOREPRO D4")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
