"""Probe D5: Unvalidated reading_high lets probe-out ambient air route WORN_VALVE_SEALS -> MW-002."""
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

    from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
    from gaslab.dna_view import GasLabDnaView
    from gaslab.process import GasLabContext, process
    from gaslab.validity_gates import sample_validity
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
    idle = GasReading(hc=350, co=0.2, co2=14.5, o2=0.2, nox=30)
    probe_out_high = GasReading(hc=0, co=0.0, co2=0.0, o2=20.9, nox=0)
    high_validity = sample_validity(probe_out_high)
    payload = process(
        idle,
        GasLabContext(dna=dna, engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=probe_out_high),
    )

    raw = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 350,
        "gas_co": 0.2,
        "gas_co2": 14.5,
        "gas_o2": 0.2,
        "gas_nox": 30,
        "gas_hc_high": 0,
        "gas_co_high": 0.0,
        "gas_co2_high": 0.0,
        "gas_o2_high": 20.9,
        "gas_nox_high": 0,
    })
    res = diagnose(raw)
    v = res.diagnostic_verdict

    if (
        high_validity == SampleValidity.INVALID
        and payload.chemical_state == ChemicalSignature.WORN_VALVE_SEALS
        and payload.sample_validity == SampleValidity.VALID
        and v.fault_code == "MW-002"
    ):
        print(
            f"REPRO D5 reading_high_validity={high_validity.value} "
            f"payload=({payload.chemical_state.value},{payload.sample_validity.value}) "
            f"diagnose={v.fault_code}({v.confidence_score:.2f}) vs reject invalid reading_high"
        )
        return 0
    print("NOREPRO D5")
    return 1


if __name__ == "__main__":
    sys.exit(main())
