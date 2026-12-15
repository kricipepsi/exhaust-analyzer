"""T-AUD-808 (T-AUD-673 D6): Rule 8.9 keeps LEAN_MIXTURE when the lean persists at high idle.

GASWIKI-05 §FAULT_LEAN_MIXTURE has no RPM gate, and GASWIKI-08 §8.9 uses the idle→2500 behaviour
to separate the lean family from a competing family. A persistent lean is removed only when
CAM_TIMING_RETARDED_MAF confirms, through ``_resolve_lean_timing_cosurvival()``.
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.resolution import apply_differentiators
from gaslab.rule_engine import classify


def _d6_dna() -> GasLabDnaView:
    """Return the GasLabDnaView used by audit/logic_20261213/probes/T-AUD-673/D6.py."""
    return GasLabDnaView(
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


def _lean_idle() -> GasReading:
    """Return the D6 lean idle reading (lambda_chem about 1.160)."""
    return GasReading(hc=120, co=0.05, co2=12.5, o2=3.0, nox=100)


def test_d6_persistent_lean_keeps_lean_mixture() -> None:
    """R2(a): the probe's pair, lean at idle and still lean at 2500 RPM (O2 3.5), keeps LEAN_MIXTURE."""
    high = GasReading(hc=150, co=0.05, co2=12.0, o2=3.5, nox=250)
    survivors = apply_differentiators(
        ["LEAN_MIXTURE", "CAM_TIMING_RETARDED_MAF"], _lean_idle(), _d6_dna(), load_ontology(),
        engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=high,
    )
    chem, _ = classify(_lean_idle(), _d6_dna(), EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=high)

    assert survivors == ["LEAN_MIXTURE"]
    assert chem == ChemicalSignature.LEAN_MIXTURE


def test_d6_persistent_lean_with_confirmed_cam_maf_drops_lean_mixture() -> None:
    """R2(b): the same lean idle with a 2500 RPM reading in the CAM_TIMING_RETARDED_MAF window removes LEAN_MIXTURE."""
    cam_maf_high = GasReading(hc=250, co=0.2, co2=12.7, o2=1.2, nox=300)  # lambda_chem about 1.047
    survivors = apply_differentiators(
        ["LEAN_MIXTURE", "CAM_TIMING_RETARDED_MAF"], _lean_idle(), _d6_dna(), load_ontology(),
        engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=cam_maf_high,
    )

    assert survivors == ["CAM_TIMING_RETARDED_MAF"]
