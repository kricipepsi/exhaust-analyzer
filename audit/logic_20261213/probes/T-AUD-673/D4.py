"""Probe D4: brettschneider.lambda_chem returns 1.0 sentinel on pure air (O2=20.9%, carbon_sum==0)."""
from __future__ import annotations

import logging
import sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[4]
    for rel in ("labs/gaslab", "apps/ui", "apps/wired"):
        p = str(root / rel)
        if p not in sys.path:
            sys.path.insert(0, p)

    logging.disable(logging.CRITICAL)

    from gaslab.brettschneider import lambda_chem
    from gaslab.contracts import EngineStateBucket, GasReading, SampleValidity
    from gaslab.dna_view import GasLabDnaView
    from gaslab.process import GasLabContext, process
    from ui_payload import build_diagnose_payload
    from wired.composition import diagnose

    dna = GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    pure_air = GasReading(hc=0, co=0.0, co2=0.0, o2=20.9, nox=0)
    lam_raw = lambda_chem(pure_air)
    payload = process(pure_air, GasLabContext(dna=dna, engine_state=EngineStateBucket.CRANKING))

    raw = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "dna_module": True,
        "triage_tier_1": "no_start_crank",
        "triage_tier_2": "cranks_no_fire",
        "triage_occurs_during": "startup",
        "triage_engine_state": "will_not_start",
        "gas_module": True,
        "gas_hc": 0,
        "gas_co": 0.0,
        "gas_co2": 0.0,
        "gas_o2": 20.9,
        "gas_nox": 0,
        "gas_lambda_measured": 2.0,
    })
    res = diagnose(raw)
    bias = res.performance_analytics.o2_sensor_bias_verdict

    if (
        lam_raw == 1.0
        and payload.sample_validity == SampleValidity.VALID
        and payload.lambda_chem == 1.0
        and bias == "O2_SENSOR_BIASED_LOW"
    ):
        print(
            f"REPRO D4 lambda_chem(pure_air)={lam_raw} cranking_validity={payload.sample_validity.value} "
            f"o2_bias={bias} vs lean ceiling 2.5 (o2_bias=None)"
        )
        return 0
    print("NOREPRO D4")
    return 1


if __name__ == "__main__":
    sys.exit(main())
