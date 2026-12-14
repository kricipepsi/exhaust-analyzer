"""Probe D12: rank_candidates omits dna in _matching_fault_candidates, dropping wideband O2 bias and CoC/Euro bounds."""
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
    from gaslab.ranking import rank_candidates
    from gaslab.rule_engine import classify

    ontology = load_ontology()
    dna_wb = GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="WIDEBAND_LINEAR",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    # Wideband O2_SENSOR_BIASED_LOW (CO 5-8%, lambda 0.77-0.85, calibrated only when dna is passed)
    wb_low = GasReading(hc=50, co=6.0, co2=9.5, o2=0.1, nox=20)
    chem, _ = classify(wb_low, dna_wb, EngineStateBucket.STABILIZED_IDLE, ontology)
    ranked_sigs = [c.signature for c in rank_candidates(wb_low, dna_wb, EngineStateBucket.STABILIZED_IDLE, ontology)]

    if (
        chem == ChemicalSignature.O2_SENSOR_BIASED_LOW
        and ChemicalSignature.O2_SENSOR_BIASED_LOW not in ranked_sigs
    ):
        print(
            f"REPRO D12 classify={chem.value} rank_candidates={[s.value for s in ranked_sigs]} "
            f"vs O2_SENSOR_BIASED_LOW present in rank_candidates"
        )
        return 0
    print("NOREPRO D12")
    return 1


if __name__ == "__main__":
    sys.exit(main())
