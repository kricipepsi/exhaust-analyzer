"""Probe D1: VVT_FAILURE catch-all swallows unmatched STABILIZED_IDLE readings instead of UNCLASSIFIED."""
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
        upstream_o2_type="WIDEBAND_LINEAR",
        has_catalyst=True,
        egr_equipped=False,
        confidence="PARTIAL",
    )
    # Near-normal reading (also era3_014: hc=180, co=0.3, co2=13.5, o2=0.6, nox=45)
    near_normal = GasReading(hc=45, co=0.05, co2=14.2, o2=0.6, nox=40)
    era3_014 = GasReading(hc=180, co=0.3, co2=13.5, o2=0.6, nox=45)
    chem_near, _ = classify(near_normal, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    chem_314, _ = classify(era3_014, dna, EngineStateBucket.STABILIZED_IDLE, ontology)

    raw = build_diagnose_payload({
        "vin": "WVWZZZ1JZ3W386752",
        "gas_module": True,
        "gas_hc": 45,
        "gas_co": 0.05,
        "gas_co2": 14.2,
        "gas_o2": 0.6,
        "gas_nox": 40,
    })
    res = diagnose(raw)
    verdict = res.diagnostic_verdict

    if (
        chem_near == ChemicalSignature.VVT_FAILURE
        and chem_314 == ChemicalSignature.VVT_FAILURE
        and verdict.fault_code == "CT-002"
        and not verdict.abstained
    ):
        print(
            f"REPRO D1 near_normal={chem_near.value} era3_014={chem_314.value} "
            f"diagnose={verdict.fault_code}/{verdict.fault_family}({verdict.confidence_score:.2f},abstained={verdict.abstained}) "
            f"vs UNCLASSIFIED (no confident cam_timing CT-002 verdict)"
        )
        return 0
    print("NOREPRO D1")
    return 1


if __name__ == "__main__":
    sys.exit(main())
