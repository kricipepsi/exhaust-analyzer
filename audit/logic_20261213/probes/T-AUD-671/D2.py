"""Probe D2: enable_delta_v2, enable_vpwr_gate, and enable_fatal_gates all default False (L3)."""

from __future__ import annotations

import inspect
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from comlab.core.fault_atlas_router import FaultAtlasRouter  # noqa: E402
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator  # noqa: E402
from comlab.core.perception_contradiction import detect  # noqa: E402


def main() -> int:
    agg_params = inspect.signature(LabPipelineAggregator.__init__).parameters
    router_params = inspect.signature(FaultAtlasRouter.__init__).parameters
    detect_params = inspect.signature(detect).parameters

    defaults = {
        "agg.enable_delta_v2": agg_params["enable_delta_v2"].default,
        "agg.enable_vpwr_gate": agg_params["enable_vpwr_gate"].default,
        "agg.enable_fatal_gates": agg_params["enable_fatal_gates"].default,
        "router.enable_delta_v2": router_params["enable_delta_v2"].default,
        "detect.enable_vpwr_gate": detect_params["enable_vpwr_gate"].default,
    }
    if all(v is False for v in defaults.values()):
        print(
            f"REPRO D2 defaults={defaults} "
            "vs active production gates (all three feature flags default False)"
        )
        return 0
    print(f"NOREPRO D2 defaults={defaults}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
