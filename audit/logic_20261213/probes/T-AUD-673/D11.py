"""Probe D11: rank_candidates/classify_top3 skip Step 0 (CRANKING & COLD_OPEN_LOOP_INVALID) and invent NORMAL_OPERATION."""
from __future__ import annotations

import sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[4]
    p = str(root / "labs/gaslab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
    from gaslab.dna_view import GasLabDnaView
    from gaslab.ontology_loader import load_ontology
    from gaslab.ranking import classify_top3, rank_candidates
    from gaslab.rule_engine import classify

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
    normal_reading = GasReading(hc=20, co=0.1, co2=14.8, o2=0.2, nox=30)
    cold_classify, _ = classify(normal_reading, dna, EngineStateBucket.COLD_OPEN_LOOP_INVALID, ontology)
    cold_ranked = rank_candidates(normal_reading, dna, EngineStateBucket.COLD_OPEN_LOOP_INVALID, ontology)
    cold_top3 = classify_top3(normal_reading, dna, EngineStateBucket.COLD_OPEN_LOOP_INVALID, ontology)

    flooded_crank = GasReading(hc=500, co=2.0, co2=1.0, o2=18.0, nox=0)
    crank_classify, _ = classify(flooded_crank, dna, EngineStateBucket.CRANKING, ontology)
    crank_top3 = classify_top3(flooded_crank, dna, EngineStateBucket.CRANKING, ontology)

    if (
        cold_classify == ChemicalSignature.SAMPLE_INVALID
        and cold_ranked[0].signature == ChemicalSignature.NORMAL_OPERATION
        and cold_top3[0][0] == "no_fault"
        and crank_classify == ChemicalSignature.RICH_MISFIRE
        and crank_top3[0][0] == "invalid_input"
    ):
        print(
            f"REPRO D11 cold_top3={cold_top3} crank_top3={crank_top3[0][0]} "
            f"vs cold=invalid_input(SAMPLE_INVALID) crank=misfire(RICH_MISFIRE)"
        )
        return 0
    print("NOREPRO D11")
    return 1


if __name__ == "__main__":
    sys.exit(main())
