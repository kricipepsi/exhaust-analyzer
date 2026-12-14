"""Probe D2: Collision rule emits RICH_MISFIRE on lean-lambda readings and air leaks."""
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
    # 1. era1_002 lean-lambda misfire (lambda 1.112 > 1.0, co=0.7 < 1.0)
    era1_002 = GasReading(hc=950, co=0.7, co2=11.0, o2=3.2, nox=35)
    chem_002, _ = classify(era1_002, dna, EngineStateBucket.STABILIZED_IDLE, ontology)

    # 2. Textbook air leak (hc=50 <= 100, co+co2=11.4 < 15.0, o2=4.5, sum=15.9, lambda=1.259)
    air_leak = GasReading(hc=50, co=0.4, co2=11.0, o2=4.5, nox=40)
    chem_leak, _ = classify(air_leak, dna, EngineStateBucket.STABILIZED_IDLE, ontology)

    raw_leak = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 50,
        "gas_co": 0.4,
        "gas_co2": 11.0,
        "gas_o2": 4.5,
        "gas_nox": 40,
    })
    res_leak = diagnose(raw_leak)
    v = res_leak.diagnostic_verdict

    if (
        chem_002 == ChemicalSignature.RICH_MISFIRE
        and chem_leak == ChemicalSignature.RICH_MISFIRE
        and v.fault_family != "exhaust_leak"
    ):
        print(
            f"REPRO D2 era1_002(lam={lambda_chem(era1_002):.3f})={chem_002.value} "
            f"air_leak(lam={lambda_chem(air_leak):.3f},co+co2=11.4)={chem_leak.value} "
            f"diagnose={v.fault_code}/{v.fault_family} vs not RICH_MISFIRE / EXHAUST_AIR_LEAK (EL-001)"
        )
        return 0
    print("NOREPRO D2")
    return 1


if __name__ == "__main__":
    sys.exit(main())
