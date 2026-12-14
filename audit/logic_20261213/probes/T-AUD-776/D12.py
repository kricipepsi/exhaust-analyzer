"""Probe D12 (T-AUD-776): RM-003 DEFINITIVE RICH_MIXTURE row can never hold under its SAMPLE_INVALID gate."""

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
    a = shim._score_rule_raw(RULES["RM-003"], obs(C.SAMPLE_INVALID))
    b = shim._score_rule_raw(RULES["RM-003"], obs(C.RICH_MIXTURE))
    if a == RULES["RM-003"].base_weight and b is None:
        print(f"REPRO D12 SAMPLE_INVALID -> {a} (no +0.10), RICH_MIXTURE -> {b} "
              "vs a reachable DEFINITIVE row (description: rich mixture when sample quality is marginal)")
        return 0
    print("NOREPRO D12")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
