"""T-AUD-810 (T-AUD-673 D8): Rule 7.6 fuel-control precondition removes only CATALYST_NOT_LIGHTING_OFF.

GASWIKI-05 gives FAULT_CATALYST_OVERWHELMED a variable lambda, so the [0.98, 1.02]
precondition of GASWIKI-07 §7.6 does not apply to it. Out of the lambda window,
CATALYST_OVERWHELMED survives only when the 2500 RPM reading also meets its
ontology gas vector (raw readings at both speeds, §7.6 routing).
"""

from __future__ import annotations

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.resolution import apply_differentiators


def _d8_dna() -> GasLabDnaView:
    """Return the GasLabDnaView used by audit/logic_20261213/probes/T-AUD-673/D8.py."""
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


def _d8_reading() -> GasReading:
    """Return the D8 rich overwhelmed reading, used at idle and at 2500 RPM by the probe."""
    return GasReading(hc=400, co=3.0, co2=11.0, o2=0.5, nox=700)


def _resolve(candidates: list[str], reading: GasReading, reading_high: GasReading) -> list[str]:
    return apply_differentiators(
        candidates,
        reading,
        _d8_dna(),
        load_ontology(),
        engine_state=EngineStateBucket.STABILIZED_IDLE,
        reading_high=reading_high,
    )


def _out_of_window(reading: GasReading) -> bool:
    return not 0.98 <= lambda_chem(reading) <= 1.02


def test_d8_dual_overwhelmed_reading_keeps_overwhelmed() -> None:
    """R3(a): the probe's dual reading keeps CATALYST_OVERWHELMED despite lambda off [0.98, 1.02]."""
    reading = _d8_reading()
    assert _out_of_window(reading)

    survivors = _resolve(["CATALYST_OVERWHELMED"], reading, _d8_reading())

    assert "CATALYST_OVERWHELMED" in survivors


def test_d8_off_window_still_removes_not_lighting_off() -> None:
    """R3(b): with lambda off [0.98, 1.02], CATALYST_NOT_LIGHTING_OFF is still removed."""
    reading = _d8_reading()
    assert _out_of_window(reading)

    survivors = _resolve(["CATALYST_NOT_LIGHTING_OFF", "CATALYST_OVERWHELMED"], reading, _d8_reading())

    assert "CATALYST_NOT_LIGHTING_OFF" not in survivors


def test_d8_high_reading_off_overwhelmed_vector_drops_overwhelmed() -> None:
    """R3(c): out of window, a 2500 RPM reading under the OVERWHELMED HC band drops CATALYST_OVERWHELMED."""
    reading = _d8_reading()
    reading_high = GasReading(hc=150, co=3.0, co2=11.0, o2=0.5, nox=700)
    assert _out_of_window(reading)
    assert _out_of_window(reading_high)

    survivors = _resolve(["CATALYST_OVERWHELMED"], reading, reading_high)

    assert "CATALYST_OVERWHELMED" not in survivors
