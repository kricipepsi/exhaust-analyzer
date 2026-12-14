"""Probe D12 (T-AUD-672): _maf_per_litre has no lower RPM bound, evaluating 0.0 on an engine-off (rpm=0) freeze frame."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import RegistryV2Router, _build_observation, _check_obd_evidence  # noqa: E402


def main() -> int:
    payload = {
        "metadata": {"engine_displacement_liters": 2.0},
        "dtc_lab_output": {
            "confirmed_dtcs": [],
            "freeze_frame": {"maf_gps": 0.0, "engine_rpm": 0, "coolant_temp_c": 85.0},
        },
    }
    obs = _build_observation(payload)
    val = obs.obd_pids["maf_per_litre"]
    lc003 = next(r for r in RegistryV2Router().rules if r.rule_id == "LC-003")
    maf_row = next(e for e in lc003.obd_evidence if e.pid == "maf_per_litre")
    matched = _check_obd_evidence(maf_row, obs)
    if val is not None and matched:
        print(f"REPRO D12 maf_per_litre(rpm=0)={val} LC-003_row_matched={matched} vs None / False (engine off)")
        return 0
    print("NOREPRO D12")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
