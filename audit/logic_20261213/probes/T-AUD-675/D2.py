"""Probe D2: rank_candidates scores a DNA-gated family at full confidence when the HIGH-confidence gate blocks its tag."""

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
from dtclab.ranking import classify_top3  # noqa: E402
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
        emissions=DtcEmissionsView(has_catalyst=False, egr_equipped=False),
        confidence=VinConfidence.HIGH,
    )
    dtc = era3_014_dtc()
    payload = DataFusionSanitizer(dna).sanitize({"$03": ["P0420"]}, dtc["raw_freeze_frame"], {})
    tags = [t.value for t in payload.routing_tags]
    top3 = classify_top3(payload, dna_view=dna)
    if "CATALYST_HISTORY" not in tags and any(f == "catalyst_failure" for f, _ in top3):
        print(f"REPRO D2 HIGH dna has_catalyst=False, P0420: routing_tags={tags} but classify_top3={top3} "
              "vs no catalyst_failure candidate (rank_candidates docstring: families 'reachable from "
              "payload.routing_tags'; DTC_VOCABULARY §4.1 HIGH strict hardware gate)")
        return 0
    print(f"NOREPRO D2 tags={tags} top3={top3}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
