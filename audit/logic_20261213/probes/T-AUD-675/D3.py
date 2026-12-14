"""Probe D3: DataFusionSanitizer never passes the DNA Euro category to evaluate_monitor, so MONITOR_ABORTED is unreachable."""

from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/dtclab", "labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from dtclab import DataFusionSanitizer  # noqa: E402
from dtclab.core import data_fusion_sanitizer as dfs  # noqa: E402
from dtclab.schemas.dna_view import (  # noqa: E402
    AirMeteringStrategy,
    DtcEmissionsView,
    DtcLabDnaView,
    EuroEmissionCategory,
    ResolvedHorizon,
    VinConfidence,
)


def era3_014_dtc() -> dict:
    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era3_014.json").read_text(encoding="utf-8")
    )
    return trace["stages"]["S1"]["output"]["raw_inputs"]["dtc"]


def main() -> int:
    dna = DtcLabDnaView(
        make="X", model="Y", model_year=2015,
        euro_emission_category=EuroEmissionCategory.EURO_6,
        air_metering_strategy=AirMeteringStrategy.MAF,
        resolved_horizon=ResolvedHorizon.HORIZON_MODERN,
        emissions=DtcEmissionsView(has_catalyst=True, egr_equipped=False),
        confidence=VinConfidence.HIGH,
    )
    calls: list[dict] = []
    orig = dfs.evaluate_monitor

    def spy(*args, **kwargs):
        calls.append(kwargs)
        return orig(*args, **kwargs)

    dfs.evaluate_monitor = spy
    try:
        DataFusionSanitizer(dna).sanitize({}, era3_014_dtc()["raw_freeze_frame"], {"MID_A1_TID_53": 0.0})
    finally:
        dfs.evaluate_monitor = orig
    keys = sorted(calls[0]) if calls else []
    if calls and "euro_emission_category" not in calls[0] and "monitor_incomplete" not in calls[0]:
        print(f"REPRO D3 evaluate_monitor kwargs={keys} with dna EURO_6 vs euro_emission_category forwarded "
              "(evaluate_monitor docstring: 'DNA-derived emissions era gate'); MONITOR_ABORTED branch dead")
        return 0
    print(f"NOREPRO D3 kwargs={keys}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
