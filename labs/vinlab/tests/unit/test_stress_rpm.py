"""Isolation tests for vinlab.overlay.stress_rpm."""

from __future__ import annotations

from vinlab.overlay.stress_rpm import stress_idle_rpm


def test_u2_noise_rpm_in_band_wins() -> None:
    assert stress_idle_rpm(noise_rpm=4500, rated_rpm=None) == 4500


def test_u2_below_band_falls_back_to_r51_from_rated_rpm() -> None:
    # U.2 below [2800, 5000] skips step 1 and takes R51 from 6000 (5000 < rated < 7500 -> 3750).
    assert stress_idle_rpm(noise_rpm=2500, rated_rpm=6000) == 3750


def test_r51_low_rated_speed_uses_three_quarters() -> None:
    assert stress_idle_rpm(noise_rpm=None, rated_rpm=4000) == 3000


def test_r51_high_rated_speed_uses_half() -> None:
    assert stress_idle_rpm(noise_rpm=None, rated_rpm=8000) == 4000


def test_r51_below_band_falls_back_to_default() -> None:
    # R51 for rated_rpm=3000 is round(0.75 * 3000) = 2250, which is below STRESS_MIN (2800).
    assert stress_idle_rpm(noise_rpm=None, rated_rpm=3000) == 3750


def test_missing_both_returns_default() -> None:
    assert stress_idle_rpm(noise_rpm=None, rated_rpm=None) == 3750
