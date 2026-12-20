"""T-AUD-1058: an idle-only reading inside both cam direction boxes emits CAM_TIMING_DIRECTION_UNKNOWN.

Idle gases do not give the cam direction (RULING_963 963-Q01/Q05); a 2500 RPM reading does (T-AUD-990). Before this
row the specificity rank alone picked CAM_TIMING_ADVANCED over CAM_TIMING_RETARDED_MAF.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _cam_direction_unknown, classify

IDLE = GasReading(hc=400, co=0.4, co2=13.9, o2=2.0, nox=14)  # inside both boxes (gas_lab_ontology.yaml)
MAF = ChemicalSignature.CAM_TIMING_RETARDED_MAF.value
ADV = ChemicalSignature.CAM_TIMING_ADVANCED.value


def _dna(**overrides: object) -> GasLabDnaView:
    defaults: dict[str, object] = dict(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    defaults.update(overrides)
    return GasLabDnaView(**defaults)  # type: ignore[arg-type]


def _classify(reading: GasReading, reading_high: GasReading | None = None) -> ChemicalSignature:
    return classify(reading, _dna(), EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=reading_high)[0]


def test_idle_only_overlap_is_direction_unknown() -> None:
    """Decisive: on the base the rank picks CAM_TIMING_ADVANCED."""
    assert _classify(IDLE) == ChemicalSignature.CAM_TIMING_DIRECTION_UNKNOWN


def test_advanced_box_only_keeps_advanced() -> None:
    """Guard: NOx 30 is above the RETARDED_MAF box (0-15), so only ADVANCED survives."""
    assert _classify(GasReading(hc=400, co=0.4, co2=13.9, o2=2.0, nox=30)) == ChemicalSignature.CAM_TIMING_ADVANCED


@pytest.mark.parametrize(
    ("reading_high", "expected"),
    [
        (GasReading(hc=200, co=0.3, co2=14.6, o2=1.0, nox=500), ChemicalSignature.CAM_TIMING_ADVANCED),
        (GasReading(hc=250, co=0.2, co2=14.2, o2=1.5, nox=300), ChemicalSignature.CAM_TIMING_RETARDED_MAF),
    ],
)
def test_2500_reading_gives_the_direction(reading_high: GasReading, expected: ChemicalSignature) -> None:
    """Guard: with a 2500 RPM reading the resolution timing gate decides (T-AUD-990), never the unknown state."""
    assert _classify(IDLE, reading_high) == expected


@pytest.mark.parametrize(
    ("best", "candidates", "has_high", "expected"),
    [
        (ADV, [ADV, MAF], False, True),
        (MAF, [MAF, ADV], False, True),
        (ADV, [ADV, MAF], True, False),
        (ADV, [ADV], False, False),
        ("GDI_INTAKE_VALVE_CARBON", ["GDI_INTAKE_VALVE_CARBON", ADV, MAF], False, False),
    ],
)
def test_helper(best: str, candidates: list[str], has_high: bool, expected: bool) -> None:
    high = GasReading(hc=200, co=0.3, co2=14.6, o2=1.0, nox=500) if has_high else None
    assert _cam_direction_unknown(best, candidates, high) is expected
