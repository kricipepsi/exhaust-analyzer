"""Probe D4 (T-AUD-676): the number_of_banks override changes nothing but the input echo."""
from __future__ import annotations

import copy
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[4]
VOLATILE = {"session_id", "submitted_at", "timestamp"}


def _flat(obj: Any, path: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key not in VOLATILE:
                out.update(_flat(value, f"{path}.{key}"))
    elif isinstance(obj, list):
        for i, value in enumerate(obj):
            out.update(_flat(value, f"{path}[{i}]"))
    else:
        out[path] = obj
    return out


def main() -> int:
    for rel in ("apps/wired", "apps/ui", "apps/wired/tests"):
        p = str(ROOT / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    from wired import diagnose
    # Re-cut by Cowork (T-AUD-895): the override's consumers read obd_inputs, so the probe must send an OBD dict.
    from test_t_aud_1a_inputs import OBD

    base = {
        "vin": "WVWZZZ1JZ3W386752",
        "gas": {"hc": 20, "co": 0.1, "co2": 14.8, "o2": 0.2, "nox": 50},
        "obd": dict(OBD),
    }
    flats = {}
    for banks in (1, 2):
        raw = copy.deepcopy(base)
        raw["overrides"] = {"number_of_banks": banks}
        flats[banks] = _flat(diagnose(raw).model_dump(mode="json"))
    diff = sorted(k for k in set(flats[1]) | set(flats[2]) if flats[1].get(k) != flats[2].get(k))
    if all(k.startswith(".user_input_echo_audit.") for k in diff):
        print(f"REPRO D4 override number_of_banks 1 vs 2 changes only {diff} "
              "vs a change at its named consumer (composition.py:212 'GASLab DNA view number_of_banks', CHARTER B2)")
        return 0
    print(f"NOREPRO D4 the override changes {diff}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
