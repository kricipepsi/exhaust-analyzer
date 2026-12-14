"""Probe D8: Dual-idle lambda precondition [0.98, 1.02] drops CATALYST_OVERWHELMED on rich multi-fault readings."""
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

    from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
    from gaslab.dna_view import GasLabDnaView
    from gaslab.ontology_loader import load_ontology
    from gaslab.rule_engine import classify
    from ui_payload import build_diagnose_payload
    from wired.composition import diagnose

    ontology = load_ontology()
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
    # Rich overwhelmed catalyst: hc=400>200, co=3.0>1.0, co2=11.0<12.0, nox=700>500, lambda=0.915
    reading = GasReading(hc=400, co=3.0, co2=11.0, o2=0.5, nox=700)
    chem_idle, _ = classify(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    chem_dual, _ = classify(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=reading)

    base_w = {
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 400,
        "gas_co": 3.0,
        "gas_co2": 11.0,
        "gas_o2": 0.5,
        "gas_nox": 700,
    }
    res_idle = diagnose(build_diagnose_payload(base_w))
    res_dual = diagnose(build_diagnose_payload({
        **base_w,
        "gas_hc_high": 400,
        "gas_co_high": 3.0,
        "gas_co2_high": 11.0,
        "gas_o2_high": 0.5,
        "gas_nox_high": 700,
    }))

    if (
        chem_idle == ChemicalSignature.CATALYST_OVERWHELMED
        and chem_dual != ChemicalSignature.CATALYST_OVERWHELMED
        and res_dual.diagnostic_verdict.confidence_score < res_idle.diagnostic_verdict.confidence_score
    ):
        print(
            f"REPRO D8 idle={chem_idle.value}({res_idle.diagnostic_verdict.confidence_score:.3f}) "
            f"dual={chem_dual.value}({res_dual.diagnostic_verdict.confidence_score:.3f}) "
            f"vs CATALYST_OVERWHELMED at both"
        )
        return 0
    print("NOREPRO D8")
    return 1


if __name__ == "__main__":
    sys.exit(main())
