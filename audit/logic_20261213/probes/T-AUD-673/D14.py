"""Probe D14: rank_candidates _sort_key ignores CATCH_ALL, letting EVAP_CANISTER_SATURATED outrank GDI_INTAKE_VALVE_CARBON."""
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
    from gaslab.ranking import MatchType, rank_candidates

    ontology = load_ontology()
    dna_gdi = GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="GDI",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    reading = GasReading(hc=200, co=1.2, co2=12.8, o2=0.2, nox=50)
    ranked = rank_candidates(reading, dna_gdi, EngineStateBucket.STABILIZED_IDLE, ontology)
    sigs = [c.signature for c in ranked]

    if (
        ChemicalSignature.EVAP_CANISTER_SATURATED in sigs
        and ChemicalSignature.GDI_INTAKE_VALVE_CARBON in sigs
    ):
        i_evap = sigs.index(ChemicalSignature.EVAP_CANISTER_SATURATED)
        i_gdi = sigs.index(ChemicalSignature.GDI_INTAKE_VALVE_CARBON)
        if i_evap < i_gdi and ranked[i_evap].match_type == MatchType.CATCH_ALL and ranked[i_gdi].match_type == MatchType.SPECIFIC:
            print(
                f"REPRO D14 EVAP_CANISTER_SATURATED(CATCH_ALL,idx={i_evap},score={ranked[i_evap].raw_score:.5f}) "
                f"before GDI_INTAKE_VALVE_CARBON(SPECIFIC,idx={i_gdi},score={ranked[i_gdi].raw_score:.5f}) "
                f"vs SPECIFIC ranked before CATCH_ALL"
            )
            return 0
    print("NOREPRO D14")
    return 1


if __name__ == "__main__":
    sys.exit(main())
