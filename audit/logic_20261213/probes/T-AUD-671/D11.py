"""Probe D11: FaultAtlasRouter never invokes injected PowerLossAnalytics (Stage D dead)."""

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

from comlab.analytics.power_loss_analytics import PowerLossAnalytics  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era1_002.json").read_text(encoding="utf-8")
    )
    raw = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    s7_in = trace["stages"]["S7"]["input"]
    gas = s7_in["gas_lab_output"]
    cyls = s7_in["metadata"]["cylinder_count"]

    expected_loss = PowerLossAnalytics.estimate_kinetic_loss(
        gas_hc=float(gas["gas_hc"]),
        gas_o2=gas["gas_o2"],
        gas_co=gas["gas_co"],
        lambda_chem=gas["lambda_chem"],
        cylinder_count=cyls,
    )
    res = diagnose(raw)
    observed_loss = res.performance_analytics.kinetic_power_loss_pct
    if expected_loss > 0.0 and observed_loss == 0.0:
        print(
            f"REPRO D11 kinetic_power_loss_pct={observed_loss} "
            f"vs PowerLossAnalytics.estimate_kinetic_loss={expected_loss}"
        )
        return 0
    print(f"NOREPRO D11 observed={observed_loss} expected={expected_loss}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
