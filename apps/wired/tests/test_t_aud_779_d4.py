"""T-AUD-779 D4: DtcLabDnaView.model is absent (None) when VinDNA knows no model, not a fabricated ''."""

from __future__ import annotations

from wired.composition import _build_dtc_dna_view, decode_vin

_VIN = "1C3ANE9L34X009518"  # the probe's decoded VIN (audit/logic_20261213/probes/T-AUD-779/D4.py)


def _vin_dna() -> dict:
    return decode_vin(_VIN).to_json_payload()


def test_decoded_vin_has_no_model_key() -> None:
    assert "model" not in _vin_dna()


def test_view_model_is_none_for_decoded_vin() -> None:
    view = _build_dtc_dna_view(_vin_dna())
    assert view is not None
    assert view.model is None


def test_view_make_unchanged() -> None:
    vin_dna = _vin_dna()
    view = _build_dtc_dna_view(vin_dna)
    assert view is not None
    assert view.make == vin_dna["make"] == "CHRYSLER"
