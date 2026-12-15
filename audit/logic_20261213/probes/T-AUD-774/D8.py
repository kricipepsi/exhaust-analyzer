"""Probe D8: PowerLossAnalytics.compute raises on a will_not_start request (gas_lab_output=None)."""

from __future__ import annotations

import sys
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.power_loss_analytics import PowerLossAnalytics  # noqa: E402
from comlab.schemas.ingestion import OrchestratorInboundRequest, SessionMetadata  # noqa: E402
from comlab.schemas.vocabulary import VinConfidence  # noqa: E402


def main() -> int:
    request = OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=None,  # admitted by _gas_required_unless_non_starter (CHARTER B4)
        symptom_dna={"environmental_conditions": {"engine_state": "will_not_start"}},
    )
    try:
        out = PowerLossAnalytics().compute(request, cylinder_count=4)
    except AttributeError as exc:
        print(
            f"REPRO D8 AttributeError({exc}) vs an abstaining PerformanceAnalytics "
            "(CHARTER B4: gas_lab_output may be None for will_not_start; COMLab is fail-closed)"
        )
        return 0
    print(f"NOREPRO D8 kinetic_power_loss_pct={out.kinetic_power_loss_pct}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
