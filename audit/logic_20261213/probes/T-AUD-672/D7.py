"""Probe D7 (T-AUD-672): _resolve_single_source reads raw gas PIDs when sample_validity=='INVALID', firing fault rules."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from ui_payload import build_diagnose_payload  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    widgets = {
        "vin": "WVWZZZ1KZ6W123456",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "gas_hc": 260,
        "gas_co": 0.1,
        "gas_co2": 3.0,
        "gas_o2": 8.0,
        "gas_nox": 20,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
    }
    res = diagnose(build_diagnose_payload(widgets))
    verdict = res.diagnostic_verdict
    reasons = [r.value for r in res.execution_meta.lab_routing_directive.reasons]
    if "GAS_SAMPLE_INVALID" in reasons and verdict.is_fault_detected and verdict.fault_family != "invalid_input":
        print(
            f"REPRO D7 fault_code={verdict.fault_code}({verdict.fault_family}, {verdict.confidence_score:.3f}) "
            f"on GAS_SAMPLE_INVALID vs abstain or invalid_input"
        )
        return 0
    print("NOREPRO D7")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
