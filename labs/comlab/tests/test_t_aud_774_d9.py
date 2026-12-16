"""T-AUD-774 D9 (T-AUD-900): the PowerLossAnalytics docstring gives the 8-cyl reference case as 11.7 %."""

from __future__ import annotations

from comlab.analytics.power_loss_analytics import PowerLossAnalytics


def test_8cyl_reference_case_returns_11_7() -> None:
    # HC 3200 ppm, O2 5.1 %, CO 0.1 %, lambda 1.25: 23.334 * 4 / 8 = 11.667, rounded once.
    assert PowerLossAnalytics.estimate_kinetic_loss(3200, 5.1, 0.1, 1.25, 8) == 11.7


def test_docstring_8cyl_reference_case_reads_11_7() -> None:
    doc = PowerLossAnalytics.__doc__ or ""
    line = next(ln for ln in doc.splitlines() if "8-cyl" in ln)
    assert "-> 11.7%" in line
