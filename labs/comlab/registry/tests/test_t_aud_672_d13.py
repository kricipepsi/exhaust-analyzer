"""T-AUD-672 D13: the v2 shim ``_PID_DISPATCH`` holds only PIDs a rule or a shim reader reads."""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from registry.integration_shim import _PID_DISPATCH

_REGISTRY = Path(__file__).resolve().parents[1]
_RULES_DIR = _REGISTRY / "rules"
_SHIM = _REGISTRY / "integration_shim.py"

_DROPPED = (
    "high_idle_co",
    "high_idle_lambda",
    "mode06_catalyst_margin_pct",
    "pre_post_cat_hc_delta_ppm",
    "pre_post_cat_co_delta_pct",
)

# T-AUD-984 decides these two keys
_KNOWN_ORPHANS = {"maf", "downstream_o2_v"}

_SHIM_READER = re.compile(r'obs\.obd_pids\.get\("([^"]+)"\)')


def _pid_values(node: Any) -> Iterator[str]:
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "pid" and isinstance(value, str):
                yield value
            yield from _pid_values(value)
    elif isinstance(node, list):
        for item in node:
            yield from _pid_values(item)


def _read_keys() -> set[str]:
    rule_pids = {
        pid for path in _RULES_DIR.glob("*.json") for pid in _pid_values(json.loads(path.read_text(encoding="utf-8")))
    }
    shim_reads = set(_SHIM_READER.findall(_SHIM.read_text(encoding="utf-8")))
    return rule_pids | shim_reads


def test_unread_keys_dropped_from_dispatch() -> None:
    assert [key for key in _DROPPED if key in _PID_DISPATCH] == []


def test_only_known_orphans_are_unread() -> None:
    assert set(_PID_DISPATCH) - _read_keys() == _KNOWN_ORPHANS
