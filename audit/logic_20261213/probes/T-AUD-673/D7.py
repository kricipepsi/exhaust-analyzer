"""Probe D7: Dual-idle dead catalyst routing is unreachable for CATALYST_NOT_LIGHTING_OFF and misses dead cats."""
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
    # GASWIKI-07 §7.6 dead catalyst: CO2 < 13.5, HC > 100, CO > 0.5, O2 > 0.5, lambda in [0.98, 1.02] at both speeds
    dead = GasReading(hc=150, co=0.7, co2=12.8, o2=0.8, nox=60)
    chem, _ = classify(dead, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=dead)

    cat_not_lit_co2_min = ontology["faults"]["CATALYST_NOT_LIGHTING_OFF"]["signature"]["co2"]["min"]

    raw = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 150,
        "gas_co": 0.7,
        "gas_co2": 12.8,
        "gas_o2": 0.8,
        "gas_nox": 60,
        "gas_hc_high": 150,
        "gas_co_high": 0.7,
        "gas_co2_high": 12.8,
        "gas_o2_high": 0.8,
        "gas_nox_high": 60,
    })
    res = diagnose(raw)
    v = res.diagnostic_verdict

    if chem != ChemicalSignature.CATALYST_OVERWHELMED and cat_not_lit_co2_min >= 13.5:
        print(
            f"REPRO D7 dead_cat_chem={chem.value} cat_not_lit_co2_min={cat_not_lit_co2_min} "
            f"diagnose={v.fault_code}({v.confidence_score:.3f}) vs CATALYST_OVERWHELMED (CF-001 1.000)"
        )
        return 0
    print("NOREPRO D7")
    return 1


if __name__ == "__main__":
    sys.exit(main())
