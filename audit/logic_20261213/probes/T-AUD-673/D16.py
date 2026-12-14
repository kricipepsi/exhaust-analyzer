"""Probe D16: resolution._resolve_lean_timing_cosurvival is unreachable dead code inside apply_differentiators."""
from __future__ import annotations

import sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[4]
    p = str(root / "labs/gaslab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from gaslab import resolution
    from gaslab.contracts import EngineStateBucket, GasReading
    from gaslab.dna_view import GasLabDnaView
    from gaslab.ontology_loader import load_ontology

    if not hasattr(resolution, "_resolve_lean_timing_cosurvival"):
        print("NOREPRO D16")
        return 1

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
    idle = GasReading(hc=300, co=0.1, co2=11.0, o2=3.0, nox=10)
    high_norm = GasReading(hc=20, co=0.1, co2=15.0, o2=0.3, nox=40)
    high_persist = GasReading(hc=250, co=0.2, co2=12.5, o2=1.8, nox=300)

    seen_both = False
    orig = resolution._resolve_lean_timing_cosurvival

    def spy(survivors: list[str], **kwargs):
        nonlocal seen_both
        if "LEAN_MIXTURE" in survivors and "CAM_TIMING_RETARDED_MAF" in survivors:
            seen_both = True
        return orig(survivors, **kwargs)

    resolution._resolve_lean_timing_cosurvival = spy
    try:
        for rh in (high_norm, high_persist):
            resolution.apply_differentiators(
                ["LEAN_MIXTURE", "CAM_TIMING_RETARDED_MAF"],
                idle,
                dna,
                ontology,
                EngineStateBucket.STABILIZED_IDLE,
                reading_high=rh,
            )
    finally:
        resolution._resolve_lean_timing_cosurvival = orig

    if not seen_both:
        print(
            "REPRO D16 _resolve_lean_timing_cosurvival never receives both LEAN_MIXTURE and "
            "CAM_TIMING_RETARDED_MAF vs reachable co-survival or dead helper removed"
        )
        return 0
    print("NOREPRO D16")
    return 1


if __name__ == "__main__":
    sys.exit(main())
