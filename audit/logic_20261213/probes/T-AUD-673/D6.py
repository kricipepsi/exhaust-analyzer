"""Probe D6: apply_differentiators drops LEAN_MIXTURE on persistent fuel-starvation lean at 2500 RPM."""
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
    idle = GasReading(hc=120, co=0.05, co2=12.5, o2=3.0, nox=100)
    high = GasReading(hc=150, co=0.05, co2=12.0, o2=3.5, nox=250)
    chem_idle_only, _ = classify(idle, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    chem_with_high, _ = classify(idle, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=high)

    raw_hi = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 120,
        "gas_co": 0.05,
        "gas_co2": 12.5,
        "gas_o2": 3.0,
        "gas_nox": 100,
        "gas_hc_high": 150,
        "gas_co_high": 0.05,
        "gas_co2_high": 12.0,
        "gas_o2_high": 3.5,
        "gas_nox_high": 250,
    })
    res_hi = diagnose(raw_hi)
    v = res_hi.diagnostic_verdict

    if (
        chem_idle_only == ChemicalSignature.LEAN_MIXTURE
        and chem_with_high != ChemicalSignature.LEAN_MIXTURE
        and v.fault_family != "lean_condition"
    ):
        print(
            f"REPRO D6 idle_only={chem_idle_only.value} with_persistent_high={chem_with_high.value} "
            f"diagnose={v.fault_code}/{v.fault_family}(abstained={v.abstained}) vs LEAN_MIXTURE (LC-001)"
        )
        return 0
    print("NOREPRO D6")
    return 1


if __name__ == "__main__":
    sys.exit(main())
