"""Probe D11 (T-AUD-776): MF-006 IGNITION_MISFIRE / TIMING_RETARDED rows can never hold under its SAMPLE_INVALID gate."""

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
    a = shim._score_rule_raw(RULES["MF-006"], obs(C.SAMPLE_INVALID))
    b = shim._score_rule_raw(RULES["MF-006"], obs(C.IGNITION_MISFIRE))
    if a == RULES["MF-006"].base_weight and b is None:
        print(f"REPRO D11 SAMPLE_INVALID -> {a} (no chemistry bonus), IGNITION_MISFIRE -> {b} "
              "vs reachable DEFINITIVE/SUGGESTIVE rows (description: SAMPLE_INVALID AND misfire-like chemistry)")
        return 0
    print("NOREPRO D11")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
