"""T-AUD-704: MY 2001-2010 PFI without o2_type hint defaults to NARROWBAND."""

from __future__ import annotations

from vinlab.models import UpstreamO2Type
from vinlab.overlay.switches import derive_upstream_o2_type


def test_pfi_2005_no_hint_defaults_to_narrowband() -> None:
    assert derive_upstream_o2_type(2005, "PORT_INJECTION", "") == UpstreamO2Type.NARROWBAND


def test_pfi_2010_no_hint_defaults_to_narrowband() -> None:
    assert derive_upstream_o2_type(2010, "PORT_INJECTION", "") == UpstreamO2Type.NARROWBAND


def test_gdi_2005_no_hint_stays_wideband_pin() -> None:
    assert derive_upstream_o2_type(2005, "GDI", "") == UpstreamO2Type.WIDEBAND_AFR


def test_pfi_2011_no_hint_stays_wideband_pin() -> None:
    assert derive_upstream_o2_type(2011, "PORT_INJECTION", "") == UpstreamO2Type.WIDEBAND_AFR


def test_pfi_2005_wb_hint_stays_wideband_pin() -> None:
    assert derive_upstream_o2_type(2005, "PORT_INJECTION", "WB") == UpstreamO2Type.WIDEBAND_AFR
