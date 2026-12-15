"""Probe D1 (T-AUD-779, Lead L1): OBDLivePayload.control_module_voltage_v defaults an unmeasured rail to 14.0 V."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired")]

logging.disable(logging.CRITICAL)

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator  # noqa: E402
from obdlab.schemas.payload import OBDLivePayload  # noqa: E402
from ui_payload import build_diagnose_payload  # noqa: E402
from wired.composition import diagnose  # noqa: E402

WIDGETS = {
    "vin": "WDD1770441J098476",
    "gas_module": True,
    "obd_module": True,
    "gas_hc": 180,
    "gas_co": 0.3,
    "gas_co2": 13.5,
    "gas_o2": 0.6,
    "gas_nox": 45,
    "obd_engine_rpm": 850,
    "obd_coolant_temp_c": 90.0,
    "obd_shrtft1": 0.0,
    "obd_longft1": 0.0,
    "obd_upstream_o2_val": 0.45,
    "active_upstream_o2_type": "NARROWBAND",
    "active_number_of_banks": 1,
    "obd_fuel_sys_status": "CL",
}


def main() -> int:
    seen: list[object] = []
    original = LabPipelineAggregator.process

    def spy(self, request):  # type: ignore[no-untyped-def]
        seen.append(request.obd_live_data.control_module_voltage_v if request.obd_live_data else "no-obd")
        return original(self, request)

    LabPipelineAggregator.process = spy  # type: ignore[method-assign]
    raw = build_diagnose_payload(WIDGETS)
    diagnose(raw)
    field = OBDLivePayload.model_fields["control_module_voltage_v"]
    typed = "control_module_voltage_v" in raw.get("obd", {})
    observed = seen[0] if seen else "not-reached"
    if not typed and (observed == 14.0 or field.default == 14.0):
        print(
            f"REPRO D1 control_module_voltage_v={observed!r} at the COMLab mirror (schema default "
            f"{field.default!r}, annotation {field.annotation}) vs None for an unmeasured rail "
            "(CHARTER B5; comlab ingestion.py:346 default None)"
        )
        return 0
    print(f"NOREPRO D1 observed={observed!r} schema default={field.default!r} typed={typed}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
