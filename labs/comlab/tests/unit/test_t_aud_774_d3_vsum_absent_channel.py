"""T-AUD-863 (T-AUD-774 D3): an absent HC or NOx channel is not computed as 0 ppm in the vsum gate."""

from __future__ import annotations

from comlab.analytics.delta_engine import DeltaEngine


def test_hc_absent_not_rejected_as_dilution() -> None:
    valid, reason = DeltaEngine._frame_gas_valid(None, 0.5, 13.0, 0.4, 50)
    assert valid, reason


def test_nox_absent_not_rejected_as_dilution() -> None:
    valid, reason = DeltaEngine._frame_gas_valid(100, 0.5, 13.0, 0.4, None)
    assert valid, reason


def test_all_channels_present_still_gated() -> None:
    valid, reason = DeltaEngine._frame_gas_valid(0, 0.5, 13.0, 0.4, 0)
    assert not valid and "vsum" in reason


def test_absent_hc_still_checks_co_co2_dilution() -> None:
    valid, reason = DeltaEngine._frame_gas_valid(None, 0.5, 4.0, 0.4, 50)
    assert not valid and "CO+CO2" in reason
