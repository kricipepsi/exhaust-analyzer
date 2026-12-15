"""Probe D9 (T-AUD-776): NS-001 / NS-002 (no-start) fire on a running engine; their rpm < 400 rows are SUGGESTIVE only."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]
logging.disable(logging.CRITICAL)

from registry import integration_shim as shim  # noqa: E402
from registry.schema_v2 import ChemistryState as C  # noqa: E402

RULES = {r.rule_id: r for r in shim.RegistryV2Router().rules}


def obs(chem=None, dtcs=(), **pids):
    return shim._Observation(chemistry_state=chem, dtcs=list(dtcs), obd_pids={k: pids.get(k) for k in shim._PID_DISPATCH})


def score(rid, o):
    return shim._score_rule(RULES[rid], o)


def main() -> int:
    ns1 = score("NS-001", obs(C.LEAN_MISFIRE, rpm=800.0, co2=12.0))
    ns2 = score("NS-002", obs(C.RICH_MISFIRE, rpm=800.0, co2=12.0))
    if ns1 is not None and ns2 is not None:
        print(f"REPRO D9 rpm 800 co2 12 -> NS-001 {ns1}, NS-002 {ns2} "
              "vs no non_starter rule (descriptions: differentiated from misfire by rpm < 400 and CO2 < 5 %)")
        return 0
    print("NOREPRO D9")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
