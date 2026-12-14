"""Probe D8: perception_contradiction.detect bypasses VPWR gate on None lambda or abnormal lambda_chem."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from comlab.core.perception_contradiction import (  # noqa: E402
    QUALIFIER_RAIL_OUT_OF_BAND,
    detect,
)


def main() -> int:
    r_none = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=None,
        era_lambda_tolerance=0.05,
        control_module_voltage_v=10.5,
        enable_vpwr_gate=True,
    )
    r_abn = detect(
        lambda_chem=1.15,
        normalized_obd_lambda=1.00,
        era_lambda_tolerance=0.05,
        control_module_voltage_v=10.5,
        enable_vpwr_gate=True,
    )
    if (
        QUALIFIER_RAIL_OUT_OF_BAND not in r_none.qualifiers
        or QUALIFIER_RAIL_OUT_OF_BAND not in r_abn.qualifiers
    ):
        print(
            f"REPRO D8 qualifiers_none={r_none.qualifiers}, qualifiers_abn={r_abn.qualifiers} "
            f"vs {QUALIFIER_RAIL_OUT_OF_BAND!r} present in both when VPWR=10.5V"
        )
        return 0
    print(
        f"NOREPRO D8 qualifiers_none={r_none.qualifiers}, qualifiers_abn={r_abn.qualifiers}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
