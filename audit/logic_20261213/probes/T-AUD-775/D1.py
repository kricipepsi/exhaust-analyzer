"""Probe D1 (T-AUD-775): EF-005 gates on SAMPLE_INVALID chemistry, which the shim always blanks, so it can never fire."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import route_case_with_diagnostics  # noqa: E402
from wired.composition import _run_gaslab  # noqa: E402


def main() -> int:
    # CO+CO2+O2 = 11.1 %: below the triangle, so GASLab emits (SAMPLE_INVALID, INVALID).
    gas = _run_gaslab({"hc": 100, "co": 0.1, "co2": 3.0, "o2": 8.0, "nox": 20}, {})
    _out, diag = route_case_with_diagnostics(
        {"gas_lab_output": gas.model_dump(), "dtc_lab_output": {"confirmed_dtcs": ["P0606", "P0171"]}}
    )
    scored = {r["rule_id"] for r in diag["scored_rules"]}
    pruned = {r["rule_id"]: r["prune_reason"] for r in diag["pruned_rules"]}
    validity = getattr(gas.sample_validity, "value", gas.sample_validity)
    if gas.chemical_state == "SAMPLE_INVALID" and validity == "INVALID" and "EF-005" not in scored:
        print(
            f"REPRO D1 gas=({gas.chemical_state},{validity}) + P0606: EF-005 pruned={pruned.get('EF-005')!r} "
            "vs EF-005 scored (its GATING SAMPLE_INVALID row satisfied)"
        )
        return 0
    print("NOREPRO D1")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
