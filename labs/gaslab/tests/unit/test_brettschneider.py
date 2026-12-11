"""Tests for gaslab.brettschneider — Brettschneider 5-gas lambda."""

from __future__ import annotations

import pytest

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import GasReading


# ---------------------------------------------------------------------------
# Success-criteria cases
# ---------------------------------------------------------------------------


def test_stoich_idle_lambda_near_unity() -> None:
    """CO=0.3, CO2=14.8, O2=0.2, HC=20, NOx=20 → λ ∈ [0.99, 1.01]."""
    reading = GasReading(hc=20, co=0.3, co2=14.8, o2=0.2, nox=20)
    result = lambda_chem(reading)
    assert 0.99 <= result <= 1.01, f"λ={result} outside [0.99, 1.01]"


def test_misfire_immunity() -> None:
    """HC=6395, CO=0.0, CO2=11.51, O2=5.46, NOx=10 → λ ∈ [0.98, 1.02].

    The masking case from GAS_WIKI §8.5: high HC + high O2 with low NOx
    is an ignition misfire, but lambda stays balanced because the raw
    fuel and raw air escape in stoichiometric proportion.
    Source: GAS_WIKI §4.3. Reading: one dead cylinder of four, T-AUD-532 R3
    (a dead cylinder gives O2 = 1.4228 × 6e-4 × HC).
    """
    reading = GasReading(hc=6395, co=0.0, co2=11.51, o2=5.46, nox=10)
    result = lambda_chem(reading)
    assert 0.98 <= result <= 1.02, f"λ={result} outside [0.98, 1.02]"


def test_5gas_required() -> None:
    """NOx omitted raises TypeError; NOx=0 with high HC stays valid.

    GasReading requires all five fields — no 4-gas fallback.
    NOx=0 is a legal reading (cold idle, rich mixture, or misfire).
    """
    # NOx omitted — must raise
    with pytest.raises(TypeError):
        GasReading(hc=1500, co=0.2, co2=8, o2=4)  # type: ignore[call-arg]

    # NOx=0 with very high HC — stays valid (T-AUD-532 R3 dead-cylinder reading)
    reading = GasReading(hc=6395, co=0.0, co2=11.51, o2=5.46, nox=0)
    result = lambda_chem(reading)
    assert 0.95 <= result <= 1.05


# ---------------------------------------------------------------------------
# Parametrised sweep — rich / stoich / lean
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("hc", "co", "co2", "o2", "nox", "lam_lo", "lam_hi", "label"),
    [
        # Rich: high CO, low O2
        (150, 1.5, 13.0, 0.1, 30, 0.90, 0.96, "rich_classic"),
        # Borderline rich
        (80, 0.6, 13.5, 0.3, 50, 0.96, 1.00, "borderline_rich"),
        # Stoich: balanced
        (20, 0.3, 14.8, 0.2, 30, 0.98, 1.02, "stoich_clean"),
        # Borderline lean
        (30, 0.1, 14.0, 1.0, 80, 1.03, 1.08, "borderline_lean"),
        # Lean: low CO, high O2
        (20, 0.05, 13.0, 2.5, 200, 1.13, 1.22, "lean_moderate"),
    ],
)
def test_parametrised_lambda(
    hc: int,
    co: float,
    co2: float,
    o2: float,
    nox: int,
    lam_lo: float,
    lam_hi: float,
    label: str,
) -> None:
    """Parametrised sweep across rich → stoich → lean."""
    reading = GasReading(hc=hc, co=co, co2=co2, o2=o2, nox=nox)
    result = lambda_chem(reading)
    assert lam_lo <= result <= lam_hi, (
        f"[{label}] λ={result:.4f} outside [{lam_lo}, {lam_hi}]"
    )


# ---------------------------------------------------------------------------
# Custom Hcv
# ---------------------------------------------------------------------------


def test_custom_hcv() -> None:
    """Custom Hcv value is used (methane=4.0 gives a different result)."""
    reading = GasReading(hc=20, co=0.3, co2=14.8, o2=0.2, nox=20)
    result_default = lambda_chem(reading)
    result_methane = lambda_chem(reading, hcv=4.0)
    # T-AUD-549: the Brettschneider water term depends on Hcv.
    assert result_methane != pytest.approx(result_default, abs=1e-6)


# ---------------------------------------------------------------------------
# T-AUD-549 — full Brettschneider equation (Directive 98/69/EC)
# ---------------------------------------------------------------------------


def test_t_aud_549_dead_cylinder_reads_stoich() -> None:
    """One dead cylinder of four: unburnt fuel and air in proportion → λ ≈ 1.

    Source: T-AUD-532 survey R3 (K1 6e-4 per ppm n-hexane).
    """
    reading = GasReading(hc=6395, co=0.0, co2=11.51, o2=5.46, nox=0)
    assert lambda_chem(reading) == pytest.approx(1.0000, abs=0.005)


def test_t_aud_549_analyser_recorded_lambda() -> None:
    """λ the corpus analysers recorded (YAML-PDF_4G_04, PDF-4G-04)."""
    yaml_pdf = GasReading(hc=1257, co=0.49, co2=10.0, o2=3.5, nox=0)
    pdf_4g = GasReading(hc=450, co=0.05, co2=13.5, o2=2.5, nox=0)
    assert lambda_chem(yaml_pdf) == pytest.approx(1.1325, abs=0.0005)
    assert lambda_chem(pdf_4g) == pytest.approx(1.1060, abs=0.0005)


def test_t_aud_549_zero_co2_is_defined() -> None:
    """CO2 0 with CO > 0: the water term is defined (no division by CO2)."""
    reading = GasReading(hc=0, co=1.0, co2=0.0, o2=15.0, nox=0)
    assert isinstance(lambda_chem(reading), float)
