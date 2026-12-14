"""Probe D9: cam_timing_rule outer O2 > 2.0 gate shadows CAM_TIMING_ADVANCED [1.2, 2.0] and omits NOx-rise check."""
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
    # 1. O2=1.8 in [1.2, 2.0] shadowed by outer reading.o2 > 2.0 gate
    idle_lo_o2 = GasReading(hc=1100, co=0.2, co2=12.0, o2=1.8, nox=25)
    high_ok = GasReading(hc=200, co=0.3, co2=13.0, o2=1.2, nox=450)
    chem_shadowed, _ = classify(idle_lo_o2, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=high_ok)

    # 2. NOx falling from 800 at idle to 400 at 2500 RPM still triggers CAM_TIMING_ADVANCED
    idle_hi_nox = GasReading(hc=400, co=0.5, co2=13.0, o2=2.1, nox=800)
    high_lo_nox = GasReading(hc=200, co=0.3, co2=13.0, o2=1.2, nox=400)
    chem_nox_drop, _ = classify(idle_hi_nox, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=high_lo_nox)

    if (
        chem_shadowed != ChemicalSignature.CAM_TIMING_ADVANCED
        and chem_nox_drop == ChemicalSignature.CAM_TIMING_ADVANCED
    ):
        print(
            f"REPRO D9 o2=1.8_shadowed={chem_shadowed.value} nox_drop_800_to_400={chem_nox_drop.value} "
            f"vs CAM_TIMING_ADVANCED on o2=1.8 and non-CAM_TIMING_ADVANCED when NOx falls"
        )
        return 0
    print("NOREPRO D9")
    return 1


if __name__ == "__main__":
    sys.exit(main())
