"""Probe D13 (T-AUD-776): SF-004 description promises a MAF under-read (< 0.30 g/s/L) that no SF-004 row tests."""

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
    r = RULES["SF-004"]
    low = score("SF-004", obs(C.LEAN_MIXTURE, maf_per_litre=0.2))
    has_low_row = any(e.pid == "maf_per_litre" and e.operator in ("lt", "le") for e in r.obd_evidence)
    if "under-read" in r.description and not has_low_row and low is None:
        print(f"REPRO D13 maf_per_litre 0.2 -> SF-004 {low}, rows {[(e.pid, e.operator, e.value) for e in r.obd_evidence if e.pid == "maf_per_litre"]} "
              "vs description: over-report or under-read, below 0.30 or above 3.5 g/s/L")
        return 0
    print("NOREPRO D13")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
