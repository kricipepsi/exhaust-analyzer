"""Brettschneider 5-gas lambda — chemistry-only, pure function.

Source: ``GAS_VOCABULARY §6`` (Lambda from chemistry — formal definition).
"""

from __future__ import annotations

import dataclasses
import math

from gaslab.contracts import HC_FACTOR, OCV, GasReading, Hcv


def lambda_chem(reading: GasReading, hcv: float | None = None) -> float:
    """Brettschneider 5-gas lambda from tailpipe chemistry.

    The full Brettschneider equation (Directive 98/69/EC), with the fuel's
    hydrogen and oxygen in the numerator's water term and HC weighted by
    ``HC_FACTOR`` (OIML R 99 K1, ppm n-hexane) in the carbon denominator.
    Raw fuel and raw air escaping a misfiring cylinder remain in
    stoichiometric proportion, so λ ≈ 1.000 even with high HC and high O₂
    (``GAS_WIKI §4.3``).

    Args:
        reading: Five raw analyser inputs (hc ppm, co/co2/o2 vol%, nox ppm).
        hcv: Fuel hydrogen-to-carbon atomic ratio. ``None`` uses
            ``contracts.Hcv``.

    Returns:
        Dimensionless lambda.  ``λ < 1`` → rich; ``λ > 1`` → lean.

    Source: ``GAS_VOCABULARY §6``.
    """
    co = reading.co
    co2 = reading.co2
    o2 = reading.o2
    hc_ppm = reading.hc
    nox_ppm = reading.nox

    h = Hcv if hcv is None else hcv

    # Directive 98/69/EC — Brettschneider λ; HC_FACTOR is K1 (ppm n-hexane → vol% C)
    hc_equiv = hc_ppm * HC_FACTOR
    carbon_sum = co2 + co + hc_equiv

    if carbon_sum == 0:
        # GAS_VOCABULARY §6.1: O₂ near 20.9 %, others ≈ 0 → λ → ∞ (pure air, probe out of tailpipe);
        # All gases ≈ 0 → 1.0 sentinel (classify() independently flags SAMPLE_INVALID).
        if o2 > 0:
            return math.inf
        return 1.0

    # Water term: 3.5·CO2/(3.5·CO2 + CO) is the directive's 3.5/(3.5 + CO/CO2),
    # defined at CO2 0; the term is 0 when CO2 + CO is 0.
    co_sum = co2 + co
    if co_sum > 0:
        water_shift = 3.5 * co2 / (3.5 * co2 + co)  # Directive 98/69/EC — water-gas equilibrium K 3.5
        water_term = (h / 4.0 * water_shift - OCV / 2.0) * co_sum
    else:
        water_term = 0.0

    numerator = co2 + co / 2.0 + o2 + water_term
    denominator = (1.0 + h / 4.0 - OCV / 2.0) * carbon_sum
    lambda_4gas = numerator / denominator  # Directive 98/69/EC

    # 5-gas NOx correction
    # vocab: GAS_VOCABULARY §6 — λ_5gas = λ_4gas + (NOx_ppm / 1e6) × 0.5 / vol_frac
    volumetric_sum = co + co2 + o2  # vocab: GAS_VOCABULARY §2 — volumetric_sum
    if volumetric_sum > 0:
        vol_frac = volumetric_sum / 100.0  # vocab: GAS_VOCABULARY §6
        nox_correction = (nox_ppm / 1_000_000.0) * 0.5 / vol_frac  # vocab: GAS_VOCABULARY §6
    else:
        nox_correction = 0.0

    return lambda_4gas + nox_correction


def lambda_combustion(reading: GasReading, hcv: float | None = None) -> float:
    """Brettschneider combustion lambda with tailpipe HC left out.

    Post-combustion HC (oil cracking in the turbine housing) enters the carbon
    denominator of ``lambda_chem``, so the analyser lambda reads below 1.00 in
    proportion to HC while combustion stays stoichiometric.  For HC 720 ppm,
    CO 0.07 %, CO2 14.8 %, O2 0 %, NOx 50 ppm: ``lambda_chem`` is 0.9699 while
    ``lambda_combustion`` (HC left out) is 0.9981 (RULING_22_23 023-Q02).
    """
    return lambda_chem(dataclasses.replace(reading, hc=0), hcv)
