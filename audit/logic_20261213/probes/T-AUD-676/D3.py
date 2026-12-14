"""Probe D3 (T-AUD-676): the _derive_horizon branch in _diagnose is never reached (dead path)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    for rel in ("apps/wired", "apps/ui"):
        p = str(ROOT / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    from wired import composition, diagnose

    calls: list[str | None] = []
    original = composition._derive_horizon

    def counting(euro: str | None) -> str:
        calls.append(euro)
        return original(euro)

    composition._derive_horizon = counting
    gas = {"hc": 20, "co": 0.1, "co2": 14.8, "o2": 0.2, "nox": 50}
    triage = {"tier_1": "rough_idle_shudder", "tier_2": "constant_vibration_shudder",
              "occurs_during": "always", "engine_state": "running", "load_state": "idle"}
    paths = {
        "decode_vin (no triage)": {"vin": "WVWZZZ1JZ3W386752", "gas": gas},
        "build_vehicle_dna (triage)": {"vin": "WVWZZZ1JZ3W386752", "gas": gas, "triage": triage},
        "fallback (bad VIN)": {"vin": "UNKNOWNVIN0000000", "gas": gas},
    }
    try:
        for raw in paths.values():
            diagnose(raw)
    finally:
        composition._derive_horizon = original
    if not calls:
        print(f"REPRO D3 _derive_horizon calls=0 over {len(paths)} VIN paths "
              "vs a reachable branch (composition.py:192 guards a key every vin_dna producer sets)")
        return 0
    print(f"NOREPRO D3 _derive_horizon called {len(calls)} times")
    return 1


if __name__ == "__main__":
    sys.exit(main())
