"""Probe D2: compute_delta_signature raises on a will_not_start request (gas_lab_output=None) with a second frame."""

from __future__ import annotations

import sys
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.delta_engine import DeltaEngine  # noqa: E402
from comlab.schemas.ingestion import (  # noqa: E402
    OrchestratorInboundRequest,
    SecondOperatingPointFrame,
    SessionMetadata,
)
from comlab.schemas.vocabulary import EngineStateBucket, VinConfidence  # noqa: E402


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
        second_operating_point=SecondOperatingPointFrame(
            rpm_state_bucket=EngineStateBucket.STRESS_IDLE,
            engine_rpm=1200,
            shrtft1=2.0,
            longft1=3.0,
        ),
    )
    try:
        sig = DeltaEngine.compute_delta_signature(request)
    except AttributeError as exc:
        print(
            f"REPRO D2 AttributeError({exc}) vs a DeltaSignature with confidence=0.0 "
            "(delta_engine.py:200-201 and :361-362: an absent gas channel is not gas-gated)"
        )
        return 0
    print(f"NOREPRO D2 signature confidence={sig.confidence} trusted={sig.validity.trusted}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
