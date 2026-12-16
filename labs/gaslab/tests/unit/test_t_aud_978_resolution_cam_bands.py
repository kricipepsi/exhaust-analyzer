"""T-AUD-978: the idle->2500 RPM cam-timing discriminators use the ontology and wiki bands.

``apply_differentiators`` kept its own copy of five cam-timing bands, narrower than the ontology signatures
(T-AUD-970) and the GASWIKI-06B boxes (T-AUD-967). A reading inside the signature but outside the stale band lost its
cam fault. Each case puts one R1 quantity between the old and the new edge and passes every other condition of its
block; λ values are ``lambda_chem`` of the reading.
Tags: NEW fails on the base (the fault is removed).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.resolution import apply_differentiators

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 4",
    fuel_delivery_type="PORT", induction_type="NA", upstream_o2_type="WIDEBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)
_MAF_HIGH = GasReading(hc=250, co=0.2, co2=14.0, o2=1.5, nox=300)  # λ 1.0579


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@pytest.mark.parametrize(
    ("fault", "reading", "reading_high"),
    [
        # MAF idle O2 4.7: old max 4.5, new max 5.0 (ontology o2 max, T-AUD-970). λ idle 1.1522.
        ("CAM_TIMING_RETARDED_MAF", GasReading(hc=1500, co=0.5, co2=13.0, o2=4.7, nox=200), _MAF_HIGH),
        # MAF idle λ 1.0692: old min 1.08, new min 1.05.
        ("CAM_TIMING_RETARDED_MAF", GasReading(hc=1500, co=0.5, co2=13.0, o2=3.0, nox=200), _MAF_HIGH),
        # MAF 2500 O2 0.8: old min 1.0, new min 0.6 (wiki 06b:50). λ idle 1.0936, λ high 1.0380.
        ("CAM_TIMING_RETARDED_MAF", GasReading(hc=1500, co=0.5, co2=13.0, o2=3.5, nox=200),
         GasReading(hc=200, co=0.15, co2=10.0, o2=0.8, nox=300)),
        # MAP idle λ 0.8950: old max 0.88, new max 0.91. λ high 0.9400.
        ("CAM_TIMING_RETARDED_MAP", GasReading(hc=800, co=2.5, co2=11.0, o2=0.2, nox=5),
         GasReading(hc=200, co=1.8, co2=11.0, o2=0.2, nox=200)),
        # ADVANCED 2500 O2 0.4: old min 0.80, new min 0.2 (wiki 06b:57). λ idle 1.0390, λ high 1.0153.
        ("CAM_TIMING_ADVANCED", GasReading(hc=400, co=0.6, co2=13.5, o2=1.5, nox=200),
         GasReading(hc=100, co=0.2, co2=10.0, o2=0.4, nox=500)),
    ],
    ids=["maf_idle_o2", "maf_idle_lambda", "maf_high_o2", "map_idle_lambda", "advanced_high_o2"],
)
def test_cam_fault_survives_inside_wiki_band(
    ontology: dict, fault: str, reading: GasReading, reading_high: GasReading,
) -> None:
    """NEW: a reading between the old and the new band edge keeps its cam-timing fault."""
    result = apply_differentiators([fault], reading, _DNA, ontology, reading_high=reading_high)
    assert result == [fault], f"{fault} inside the GASWIKI-06B band should survive, got {result}"
