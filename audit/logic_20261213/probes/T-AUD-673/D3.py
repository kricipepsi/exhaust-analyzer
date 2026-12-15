"""Probe D3: _specificity sums unnormalized ppm + vol% + lambda, making LEAN_MIXTURE beat LEAN_MISFIRE."""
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
    from gaslab.rule_engine import _specificity, classify
    from ui_payload import build_diagnose_payload
    from wired.composition import diagnose

    ontology = load_ontology()
    faults = ontology["faults"]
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
    reading = GasReading(hc=250, co=0.05, co2=11.0, o2=5.0, nox=100)
    chem, _ = classify(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    spec_mix = _specificity("LEAN_MIXTURE", faults)
    spec_mis = _specificity("LEAN_MISFIRE", faults)

    raw = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 250,
        "gas_co": 0.05,
        "gas_co2": 11.0,
        "gas_o2": 5.0,
        "gas_nox": 100,
    })
    res = diagnose(raw)
    v = res.diagnostic_verdict

    if chem == ChemicalSignature.LEAN_MIXTURE and spec_mix < spec_mis and v.abstained:
        print(
            f"REPRO D3 chem={chem.value} spec(LEAN_MIXTURE={spec_mix:.2f}<LEAN_MISFIRE={spec_mis:.2f}) "
            f"abstained={v.abstained} vs LEAN_MISFIRE (abstained=False)"
        )
        return 0
    print("NOREPRO D3")
    return 1


if __name__ == "__main__":
    sys.exit(main())
