"""Probe D6 (T-AUD-672): sample_validity=='INVALID' clears chemistry_state, making SAMPLE_INVALID rules unreachable."""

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
    gas_out = _run_gaslab({"hc": 100, "co": 0.1, "co2": 3.0, "o2": 8.0, "nox": 20}, {})
    _out, diag = route_case_with_diagnostics(
        {
            "gas_lab_output": gas_out.model_dump(),
            "dtc_lab_output": {"confirmed_dtcs": ["P0606", "P0300", "P0172"]},
        }
    )
    pruned = {r["rule_id"]: r for r in diag["pruned_rules"]}
    dead = [rid for rid in ("EF-005", "MF-006", "RM-003") if pruned.get(rid, {}).get("prune_reason") == "chemistry"]
    if gas_out.chemical_state == "SAMPLE_INVALID" and gas_out.sample_validity.value == "INVALID" and len(dead) == 3:
        print(
            f"REPRO D6 gas=({gas_out.chemical_state},{gas_out.sample_validity.value}) "
            f"chemistry_pruned={dead} vs SAMPLE_INVALID GATING rules evaluable"
        )
        return 0
    print("NOREPRO D6")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
