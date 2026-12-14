"""Probe D10: _definitive_match recomputes sample_validity, clobbering classify()'s EXTERNAL_O2_SUSPECT upgrade."""
from __future__ import annotations

import sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[4]
    p = str(root / "labs/gaslab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
    from gaslab.dna_view import GasLabDnaView
    from gaslab.ontology_loader import load_ontology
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
    # Same triangle sum (16.4 in (16.0, 17.5]), co+co2 < 15.0, fuel_trim=10.0 -> both trigger external_o2_warning.
    # co=0.4 triggers collision_rule inside _definitive_match, which clobbers validity back to VALID.
    r_collision = GasReading(hc=50, co=0.4, co2=11.5, o2=4.5, nox=40)
    r_bound = GasReading(hc=50, co=0.2, co2=11.7, o2=4.5, nox=40)

    chem_c, val_c = classify(r_collision, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=10.0)
    chem_b, val_b = classify(r_bound, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=10.0)

    if (
        chem_c == ChemicalSignature.EXHAUST_AIR_LEAK
        and val_c == SampleValidity.VALID
        and chem_b == ChemicalSignature.EXHAUST_AIR_LEAK
        and val_b == SampleValidity.EXTERNAL_O2_SUSPECT
    ):
        print(
            f"REPRO D10 co=0.4_validity={val_c.value} co=0.2_validity={val_b.value} "
            f"vs EXTERNAL_O2_SUSPECT for both"
        )
        return 0
    print("NOREPRO D10")
    return 1


if __name__ == "__main__":
    sys.exit(main())
