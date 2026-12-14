"""Probe D13: rank_candidates tags CAM_TIMING_* as MatchType.DEFINITIVE (ceiling 0.90) instead of SPECIFIC (0.80)."""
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
    from gaslab.ranking import MatchType, classify_top3, rank_candidates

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
    reading = GasReading(hc=1200, co=0.2, co2=11.5, o2=3.0, nox=10)
    ranked = rank_candidates(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    top3 = classify_top3(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)

    if (
        ranked
        and ranked[0].signature == ChemicalSignature.CAM_TIMING_RETARDED_MAF
        and ranked[0].match_type == MatchType.DEFINITIVE
        and top3[0][1] > 0.80
    ):
        print(
            f"REPRO D13 match_type={ranked[0].match_type.value} top3_conf={top3[0][1]:.4f} "
            f"vs SPECIFIC (ceiling <= 0.80)"
        )
        return 0
    print("NOREPRO D13")
    return 1


if __name__ == "__main__":
    sys.exit(main())
