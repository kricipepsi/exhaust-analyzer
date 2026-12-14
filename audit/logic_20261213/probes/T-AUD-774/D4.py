"""Probe D4: an untrusted operating-point pair is labelled degradation_mode="FULL_FUSION"."""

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
    GasLabPayload,
    OrchestratorInboundRequest,
    SecondOperatingPointFrame,
    SessionMetadata,
)
from comlab.schemas.vocabulary import EngineStateBucket, SampleValidity, VinConfidence  # noqa: E402


def main() -> int:
    request = OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid4(),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state="NORMAL_OPERATION",
            gas_co=0.1, gas_hc=50, gas_co2=14.5, gas_o2=0.3, gas_nox=10,
            lambda_chem=1.0, sample_validity=SampleValidity.VALID,
        ),
        second_operating_point=SecondOperatingPointFrame(
            rpm_state_bucket=EngineStateBucket.REGULATORY_HIGH_IDLE,
            engine_rpm=2500,
            gas_hc=50, gas_co=0.1, gas_co2=14.5, gas_o2=0.3, gas_nox=10, lambda_chem=1.0,
            rpm_stable=False,  # wiki: delta-relations/08 - RPM not settled, so the pair is untrusted
        ),
    )
    sig = DeltaEngine.compute_delta_signature(request)
    if not sig.validity.trusted and sig.degradation_mode == "FULL_FUSION":
        print(
            f"REPRO D4 untrusted pair degradation_mode={sig.degradation_mode!r} vs 'SINGLE_POINT' "
            "(delta_engine.py:210-211 keeps the single-point path; OBD_VOCABULARY: FULL_FUSION = all four labs "
            "reported cleanly)"
        )
        return 0
    print(f"NOREPRO D4 trusted={sig.validity.trusted} degradation_mode={sig.degradation_mode!r}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
