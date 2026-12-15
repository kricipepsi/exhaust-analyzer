"""Probe D13 (T-AUD-672): Five _PID_DISPATCH entries are resolved on every call but never read by any rule or shim."""

from __future__ import annotations

import logging
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import _DEFAULT_RULES_DIR, _PID_DISPATCH, _load_all_rulesets  # noqa: E402

_TARGET_DEAD = (
    "high_idle_co",
    "high_idle_lambda",
    "mode06_catalyst_margin_pct",
    "pre_post_cat_hc_delta_ppm",
    "pre_post_cat_co_delta_pct",
)


def main() -> int:
    rules = _load_all_rulesets(_DEFAULT_RULES_DIR)
    rule_pids = {ev.pid for r in rules for ev in r.obd_evidence}
    shim_src = (ROOT / "labs" / "comlab" / "registry" / "integration_shim.py").read_text(encoding="utf-8")
    still_dead = []
    for pid in _TARGET_DEAD:
        if pid not in _PID_DISPATCH:
            continue
        in_rules = pid in rule_pids
        # Count occurrences in shim source outside the single _PID_DISPATCH entry line
        hits = re.findall(rf'["\']{re.escape(pid)}["\']', shim_src)
        # Entry line has both the key and the field name (2 occurrences); >2 means another reader exists
        if not in_rules and len(hits) <= 2:
            still_dead.append(pid)
    if still_dead:
        print(f"REPRO D13 unread_dispatch_pids={still_dead} vs [] (all dispatched PIDs consumed)")
        return 0
    print("NOREPRO D13")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
