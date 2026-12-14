"""Probe D4 (T-AUD-672): downstream_o2_v activates unused C4 LEAK gate and overrides C5 VACUUM_LEAK_TRIM_PATTERN."""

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
    base = {
        "vin": "WVWZZZ1KZ6W123456",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "gas_hc": 60,
        "gas_co": 0.1,
        "gas_co2": 13.0,
        "gas_o2": 1.5,
        "gas_nox": 80,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 90.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
        "stft_idle_pct": 15.0,
        "ltft_idle_pct": 10.0,
        "stft_2500_pct": 2.0,
        "ltft_2500_pct": 0.0,
    }
    without_ds = diagnose(build_diagnose_payload(base)).diagnostic_verdict
    with_ds = diagnose(
        build_diagnose_payload({**base, "active_downstream_o2_present": True, "obd_downstream_o2_v": 0.70})
    ).diagnostic_verdict
    if without_ds.fault_family in {"lean_condition", "vacuum_leak"} and with_ds.fault_family == "exhaust_leak":
        print(
            f"REPRO D4 with_downstream_o2_v={with_ds.fault_code}({with_ds.fault_family}) "
            f"vs without={without_ds.fault_code}({without_ds.fault_family})"
        )
        return 0
    print("NOREPRO D4")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
