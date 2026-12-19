"""T-AUD-858: a VIN whose model year cannot be decoded raises YearOutOfScopeError (basic mode).

R1/R2: unknown model year is not known to be in 1990-2010, so the decoder refuses it rather than silently
defaulting to HORIZON_LEGACY or deriving an upstream O2 type from an invented year 2000.
"""

from __future__ import annotations

import pytest

import vinlab
import vinlab.decoder
from vinlab.decoder import YearOutOfScopeError
from vinlab.models import Horizon


def test_unknown_year_type_code_vin_raises_year_out_of_scope() -> None:
    """(a) Decisive: Mercedes type-code VIN with no model year raises YearOutOfScopeError."""
    with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
        vinlab.decode("WDD1770441J098476")


@pytest.mark.parametrize(
    "vin",
    [
        pytest.param("WVWZZZ1KZ0P012480", id="port_injection_yearless"),
        pytest.param("VF7SA5FR80W511081", id="gdi_yearless"),
    ],
)
def test_unknown_year_port_and_gdi_raise_without_o2_derivation(
    monkeypatch: pytest.MonkeyPatch,
    vin: str,
) -> None:
    """(b) Decisive: year-less PORT_INJECTION and GDI VINs raise YearOutOfScopeError; no O2 type derived."""
    called = False

    def _forbid_o2_derivation(*args: object, **kwargs: object) -> object:
        nonlocal called
        called = True
        raise AssertionError("derive_upstream_o2_type must not be called for a year-less VIN")

    monkeypatch.setattr(vinlab.decoder, "derive_upstream_o2_type", _forbid_o2_derivation)

    with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
        vinlab.decode(vin)

    assert not called


def test_in_scope_2005_vin_decodes_with_horizon() -> None:
    """(c) Guard: an in-scope 2005 VIN still decodes with its model year and ADAPTIVE horizon."""
    dna = vinlab.decode("WDBSK74F75F093354")
    assert dna.model_year == 2005
    assert dna.resolved_horizon == Horizon.ADAPTIVE
