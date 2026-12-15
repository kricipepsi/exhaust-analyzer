"""Probe D7: derive_pre_cat_lambda maps a lean-peak narrowband voltage to a rich lambda (0.95)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.power_loss_analytics import PowerLossAnalytics  # noqa: E402


def main() -> int:
    lam = PowerLossAnalytics.derive_pre_cat_lambda("HORIZON_LEGACY", pre_cat_narrowband_volt=0.15)
    if lam < 1.0:
        print(
            f"REPRO D7 0.15 V -> lambda {lam} (rich) vs lambda > 1.0 (lean) "
            "(OBD_VOCABULARY §12.1: lean peak 0.10-0.20 V; the docstring cites a 3-zone mapping)"
        )
        return 0
    print(f"NOREPRO D7 0.15 V -> lambda {lam}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
