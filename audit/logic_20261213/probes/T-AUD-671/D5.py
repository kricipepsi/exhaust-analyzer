"""Probe D5: cranking sets suppress_obd_live_pids=True yet OBD live data still alters verdict."""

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

from wired.composition import diagnose  # noqa: E402


def main() -> int:
    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era3_014.json").read_text(encoding="utf-8")
    )
    raw_with_obd = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw_with_obd["triage"]["engine_state"] = "cranking"
    raw_with_obd["obd"]["shrtft1"] = 20.0
    raw_with_obd["obd"]["longft1"] = 20.0
    raw_with_obd["obd"]["pid_oxygen_sensor_volts"] = 0.05
    raw_with_obd["dtc"] = None

    raw_no_obd = copy.deepcopy(raw_with_obd)
    raw_no_obd.pop("obd", None)

    res_obd = diagnose(raw_with_obd)
    res_no = diagnose(raw_no_obd)
    suppressed = res_obd.execution_meta.lab_routing_directive.suppress_obd_live_pids
    if (
        suppressed is True
        and res_obd.diagnostic_verdict.fault_code != res_no.diagnostic_verdict.fault_code
    ):
        print(
            f"REPRO D5 suppress_obd_live_pids={suppressed} with_obd={res_obd.diagnostic_verdict.fault_code} "
            f"vs no_obd={res_no.diagnostic_verdict.fault_code} (expected identical when OBD live PIDs suppressed)"
        )
        return 0
    print(
        f"NOREPRO D5 suppress_obd_live_pids={suppressed} "
        f"with_obd={res_obd.diagnostic_verdict.fault_code} "
        f"no_obd={res_no.diagnostic_verdict.fault_code}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
