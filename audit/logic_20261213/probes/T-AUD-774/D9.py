"""Probe D9: the class docstring reference case (8-cyl misfire -> 11.6 %) disagrees with the code."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.power_loss_analytics import PowerLossAnalytics  # noqa: E402


def main() -> int:
    # Re-cut by Cowork (T-AUD-900): compare the code to the value the docstring states, not to a fixed 11.6.
    import re

    doc = PowerLossAnalytics.__doc__ or ""
    m = re.search(r"8-cyl[^\n]*?->\s*([0-9.]+)\s*%", doc)
    stated = float(m.group(1)) if m else None
    got = PowerLossAnalytics.estimate_kinetic_loss(
        gas_hc=3200.0, gas_o2=5.1, gas_co=0.1, lambda_chem=1.25, cylinder_count=8
    )
    if stated is None or got != stated:
        print(f"REPRO D9 8-cyl reference case -> {got} vs docstring {stated} (power_loss_analytics.py:33)")
        return 0
    print(f"NOREPRO D9 8-cyl reference case -> {got} matches docstring")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
