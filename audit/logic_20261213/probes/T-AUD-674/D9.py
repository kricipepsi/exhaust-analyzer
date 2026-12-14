"""Probe D9 (T-AUD-674): _apply_unit_conversions drops alternate-unit value when canonical key is None."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BOUNDS_PATH = ROOT / "labs/obdlab/obdlab/config/physical_sensor_bounds.json"


def main() -> int:
    p = str(ROOT / "labs/obdlab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from obdlab.core.pid_ingestion_validator import PIDIngestionValidator

    validator = PIDIngestionValidator(BOUNDS_PATH)
    out = validator.validate_and_convert(
        {
            "coolant_temp_c": None,
            "coolant_temp_f": 194.0,
            "manifold_vacuum_kpa": None,
            "manifold_vacuum_inhg": 20.0,
        }
    )
    if out.get("coolant_temp_c") is None or out.get("manifold_vacuum_kpa") is None:
        print(
            f"REPRO D9 ect={out.get('coolant_temp_c')},map={out.get('manifold_vacuum_kpa')} "
            "vs ect=90.0,map=33.60 (alternate-unit values dropped)"
        )
        return 0
    print("NOREPRO D9")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
