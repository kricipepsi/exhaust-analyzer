"""Probe D5 (T-AUD-775): CT-005 description gates on P0010-P0023; its GATING row also holds P0024 and P0025."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import route_case_with_diagnostics  # noqa: E402


def _fires(code: str) -> bool:
    _out, diag = route_case_with_diagnostics({"dtc_lab_output": {"confirmed_dtcs": [code]}})
    return any(r["rule_id"] == "CT-005" for r in diag["scored_rules"])


def main() -> int:
    extra = [c for c in ("P0024", "P0025") if _fires(c)]
    if extra:
        print(f"REPRO D5 CT-005 fires on {extra} vs description range P0010-P0023")
        return 0
    print("NOREPRO D5")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
