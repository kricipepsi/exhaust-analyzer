"""Probe D6 (T-AUD-776): OV-003 (head gasket, ceiling 0.82) never leads overheating; OV-001 holds 0.85 whenever ECT > 115 degC."""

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
    o = obs(C.COOLANT_LEAK_INTERNAL, dtcs=["P0117"], ect_c=120.0, rpm=1100.0)
    ov1, ov3 = score("OV-001", o), score("OV-003", o)
    if ov1 is not None and ov3 is not None and ov1 > ov3:
        print(f"REPRO D6 ECT 120 + P0117 + COOLANT_LEAK_INTERNAL -> OV-001 {ov1} > OV-003 {ov3} "
              "vs OV-003 leads (its own full evidence set; OV-001 fires on ECT alone)")
        return 0
    print("NOREPRO D6")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
