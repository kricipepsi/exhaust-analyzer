"""Probe D10 (T-AUD-776): MW-004 DEFINITIVE INCOMPLETE_COMBUSTION row can never hold under its WORN_ENGINE gate."""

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
    a, b = score("MW-004", obs(C.WORN_ENGINE)), score("MW-004", obs(C.INCOMPLETE_COMBUSTION))
    if a == RULES["MW-004"].base_weight and b is None:
        print(f"REPRO D10 WORN_ENGINE -> {a} (no +0.10), INCOMPLETE_COMBUSTION -> {b} "
              "vs a reachable DEFINITIVE row (description: INCOMPLETE_COMBUSTION is DEFINITIVE)")
        return 0
    print("NOREPRO D10")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
