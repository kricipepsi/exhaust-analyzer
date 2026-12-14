"""Probe D8 (T-AUD-776): VL-003 ceiling 0.80 < base_weight 0.85; it loses to VL-001 on lean gas and fires on rich gas."""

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
    lean = obs(C.LEAN_MIXTURE, map_kpa=60.0, longft1=25.0, shrtft1=20.0)
    rich = obs(C.RICH_MIXTURE, map_kpa=60.0)
    vl1, vl3, vl3_rich = score("VL-001", lean), score("VL-003", lean), score("VL-003", rich)
    if vl1 is not None and vl3 is not None and vl1 > vl3 and vl3_rich is not None:
        print(f"REPRO D8 lean MAP 60 trims 25/20 -> VL-001 {vl1} > VL-003 {vl3}; RICH_MIXTURE MAP 60 -> VL-003 {vl3_rich} "
              "vs VL-003 leads only with its LEAN_MIXTURE row (description: large-bore leak with LEAN_MIXTURE)")
        return 0
    print("NOREPRO D8")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
