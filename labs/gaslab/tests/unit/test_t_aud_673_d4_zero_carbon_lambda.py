"""T-AUD-806 (T-AUD-673 D4): zero-carbon lambda_chem behaviour.

Pure air (carbon_sum == 0, o2 > 0) returns +inf per GAS_VOCABULARY §6.1 and
process() clamps it to the 2.5 lean ceiling. The all-zero sample keeps its
1.0 sentinel.
"""

from __future__ import annotations

import math

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.process import GasLabContext, process


def _probe_dna() -> GasLabDnaView:
    """Return the GasLabDnaView used by audit/logic_20261213/probes/T-AUD-673/D4.py."""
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


def test_pure_air_zero_carbon_returns_positive_infinity() -> None:
    """Zero carbon with oxygen present (pure air) yields +inf (GAS_VOCABULARY §6.1)."""
    pure_air = GasReading(hc=0, co=0.0, co2=0.0, o2=20.9, nox=0)
    assert lambda_chem(pure_air) == math.inf


def test_process_clamps_pure_air_lambda_to_lean_ceiling_at_cranking() -> None:
    """process() clamps pure-air +inf lambda to the 2.5 lean ceiling at CRANKING."""
    pure_air = GasReading(hc=0, co=0.0, co2=0.0, o2=20.9, nox=0)
    payload = process(pure_air, GasLabContext(dna=_probe_dna(), engine_state=EngineStateBucket.CRANKING))
    assert payload.lambda_chem == 2.5


def test_normal_reading_returns_finite_stoichiometric_lambda() -> None:
    """A normal combustion reading still returns a finite lambda in [0.9, 1.1]."""
    normal = GasReading(hc=80, co=0.2, co2=14.5, o2=0.5, nox=100)
    lam = lambda_chem(normal)
    assert math.isfinite(lam)
    assert 0.9 <= lam <= 1.1


def test_all_zero_reading_keeps_one_point_zero_sentinel() -> None:
    """An all-zero reading keeps the 1.0 sentinel (GAS_VOCABULARY §6.1)."""
    all_zero = GasReading(hc=0, co=0.0, co2=0.0, o2=0.0, nox=0)
    assert lambda_chem(all_zero) == 1.0
