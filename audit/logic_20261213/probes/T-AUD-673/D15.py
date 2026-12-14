"""Probe D15: audits.find_uncovered_overlaps hides overlapping pairs whenever either fault has any dna_gate."""
from __future__ import annotations

import sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[4]
    p = str(root / "labs/gaslab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from gaslab.audits import find_uncovered_overlaps
    from gaslab.contracts import GasReading
    from gaslab.dna_view import GasLabDnaView
    from gaslab.ontology_loader import load_ontology
    from gaslab.resolution import apply_differentiators, find_overlaps

    ontology = load_ontology()
    overlaps = set(find_overlaps(ontology))
    uncovered = set(find_uncovered_overlaps(ontology))

    # Overlapping pair where EGR_STUCK_OPEN has dna_gate(egr_equipped=True) and WORN_VALVE_SEALS has no gate:
    # on any EGR-equipped vehicle BOTH survive apply_differentiators, yet find_uncovered_overlaps skips it.
    pair = ("EGR_STUCK_OPEN", "WORN_VALVE_SEALS")
    dna_egr = GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=True,
        confidence="HIGH",
    )
    reading = GasReading(hc=200, co=0.2, co2=13.5, o2=0.4, nox=40)
    survivors = apply_differentiators(list(pair), reading, dna_egr, ontology)

    if pair in overlaps and len(survivors) == 2 and pair not in uncovered:
        print(
            f"REPRO D15 pair={pair} both_survive={survivors} in_uncovered=False "
            f"vs reported as uncovered overlap (single-sided dna_gate does not separate on egr_equipped=True)"
        )
        return 0
    print("NOREPRO D15")
    return 1


if __name__ == "__main__":
    sys.exit(main())
