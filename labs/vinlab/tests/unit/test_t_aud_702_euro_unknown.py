"""T-AUD-702 (F-C6-1): unknown euro_emission_category stays None, never EURO_1."""

from __future__ import annotations

import importlib

from vinlab import decode
from vinlab.models import EuroEmissionCategory, Horizon, VinDNA

# 2010 VW Golf (BSE engine, no euro_norm in vref.db) — fallback euro path
_FALLBACK_2010_VIN = "WVWZZZ1KZAP012480"
# 2010 Citroen (5FR engine, euro5 in vref.db) — known euro path (must stay unchanged)
_KNOWN_EURO5_VIN = "VF7SA5FR8AW511081"


def test_default_vindna_euro_is_none() -> None:
    """VinDNA default euro_emission_category is None (unknown), not EURO_1."""
    dna = VinDNA(vin="X" * 17)
    assert dna.euro_emission_category is None


def test_fallback_decode_has_euro_none_and_year_horizon() -> None:
    """A fallback decode with unknown euro_norm returns euro None and year-derived horizon."""
    dna = decode(_FALLBACK_2010_VIN)
    assert dna.model_year == 2010
    assert dna.euro_emission_category is None
    assert dna.resolved_horizon == Horizon.ADAPTIVE


def test_known_euro_decode_is_unchanged() -> None:
    """A decode whose vref.db row states a recognised euro_norm keeps that enum."""
    dna = decode(_KNOWN_EURO5_VIN)
    assert dna.euro_emission_category == EuroEmissionCategory.EURO_5
    assert dna.resolved_horizon == Horizon.MODERN


def test_from_json_roundtrip_with_euro_none() -> None:
    """VinDNA with euro_emission_category=None round-trips cleanly through JSON."""
    dna = decode(_FALLBACK_2010_VIN)
    payload = dna.to_json_payload()
    assert payload["euro_emission_category"] is None
    reconstituted = VinDNA.from_json(payload)
    assert reconstituted.euro_emission_category is None
    assert reconstituted.resolved_horizon == dna.resolved_horizon


def test_composition_euro_none_matches_absent() -> None:
    """Composition treats euro_emission_category=None identically to absent (never 'None')."""
    comp = importlib.import_module("wired.composition")

    # 1. _derive_horizon: None and absent take the same path
    h_none = comp._derive_horizon(None)
    h_absent = comp._derive_horizon({}.get("euro_emission_category"))
    assert h_none == h_absent == "HORIZON_MODERN"

    # 2. _build_gas_dna_view: None does not become 'None' and matches absent
    gas_none = comp._build_gas_dna_view({"euro_emission_category": None})
    gas_absent = comp._build_gas_dna_view({})
    assert gas_none.euro_emission_category != "None"
    assert gas_none.euro_emission_category == gas_absent.euro_emission_category

    # 3. _build_dtc_dna_view: None and absent both map to UNKNOWN
    base_vin_dna = {
        "make": "VW",
        "model_year": 2010,
        "air_metering_strategy": "MAP_ONLY_SPEED_DENSITY",
        "resolved_horizon": "HORIZON_ADAPTIVE",
        "confidence": "PARTIAL",
        "emissions": {"has_catalyst": True, "egr_equipped": False},
    }
    dtc_none = comp._build_dtc_dna_view({**base_vin_dna, "euro_emission_category": None})
    dtc_absent = comp._build_dtc_dna_view(dict(base_vin_dna))
    assert dtc_none is not None and dtc_absent is not None
    assert dtc_none.euro_emission_category.value == "UNKNOWN"
    assert dtc_none.euro_emission_category == dtc_absent.euro_emission_category
