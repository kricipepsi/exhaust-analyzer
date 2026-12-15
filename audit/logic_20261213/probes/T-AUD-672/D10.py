"""Probe D10 (T-AUD-672): _PID_DISPATCH resolves ect_c/maf from freeze-frame only, ignoring live OBD coolant_temp_c/MAF."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import _build_observation  # noqa: E402
from ui_payload import build_diagnose_payload  # noqa: E402
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    widgets = {
        "vin": "WVWZZZ1KZ6W123456",
        "gas_module": True,
        "obd_module": True,
        "dtc_module": False,
        "gas_hc": 80,
        "gas_co": 0.2,
        "gas_co2": 13.8,
        "gas_o2": 0.5,
        "gas_nox": 120,
        "obd_engine_rpm": 800,
        "obd_coolant_temp_c": 120.0,
        "obd_shrtft1": 0.0,
        "obd_longft1": 0.0,
        "obd_upstream_o2_val": 0.45,
        "active_upstream_o2_type": "NARROWBAND",
        "active_number_of_banks": 1,
        "obd_fuel_sys_status": "CL",
    }
    res = diagnose(build_diagnose_payload(widgets))
    obs = _build_observation({"obd_live_data": {"coolant_temp_c": 120.0, "mass_airflow_gps": 10.0}})
    if (
        obs.obd_pids["ect_c"] is None
        and obs.obd_pids["maf"] is None
        and res.diagnostic_verdict.fault_family != "overheating"
    ):
        print(
            f"REPRO D10 ect_c={obs.obd_pids['ect_c']} maf={obs.obd_pids['maf']} "
            f"verdict={res.diagnostic_verdict.fault_code}({res.diagnostic_verdict.fault_family}) "
            f"vs ect_c=120.0 maf=10.0 / overheating"
        )
        return 0
    print("NOREPRO D10")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
