"""T-AUD-661 F-C1-6: which rule preconditions REG-V2 enforces today (GDI) and which it never reads (VVT)."""
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT / "labs/comlab", ROOT / "audit/scratch/C1"):
    sys.path.insert(0, str(_p))
logging.disable(logging.CRITICAL)

import inspect  # noqa: E402

import registry.integration_shim as shim  # noqa: E402

rules = shim.RegistryV2Router().rules
pre = [(r.rule_id, r.precondition) for r in rules if r.precondition]
print("rules with precondition:", pre)
src = inspect.getsource(shim)
print("shim reads vvt_equipped:", "vvt_equipped" in src, "| gdi gate const:", shim._GATING_KEY_GDI)
for rid, p in pre:
    r = next(x for x in rules if x.rule_id == rid)
    pruned = {h: shim._hardware_gate(r, {"horizon_ctx": h, "metadata": {}})
              for h in ("HORIZON_LEGACY", "HORIZON_MODERN")}
    print(rid, repr(p), "pruned:", pruned)
