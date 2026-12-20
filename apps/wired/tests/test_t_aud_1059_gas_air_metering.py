"""T-AUD-1059: GasLabDnaView carries air_metering_strategy from vin_dna."""

from __future__ import annotations

from wired import composition


def test_build_gas_dna_view_projects_maf_only() -> None:
    """(a) Decisive: MAF_ONLY passes through unchanged."""
    view = composition._build_gas_dna_view({"air_metering_strategy": "MAF_ONLY"})
    assert view.air_metering_strategy == "MAF_ONLY"


def test_build_gas_dna_view_projects_map_only_speed_density() -> None:
    """(b) Decisive: MAP_ONLY_SPEED_DENSITY passes through unchanged."""
    view = composition._build_gas_dna_view(
        {"air_metering_strategy": "MAP_ONLY_SPEED_DENSITY"}
    )
    assert view.air_metering_strategy == "MAP_ONLY_SPEED_DENSITY"


def test_build_gas_dna_view_missing_strategy_defaults_unknown() -> None:
    """(c) Decisive: missing key defaults to UNKNOWN."""
    view = composition._build_gas_dna_view({})
    assert view.air_metering_strategy == "UNKNOWN"


def test_build_gas_dna_view_bogus_strategy_defaults_unknown() -> None:
    """(d) Decisive: unrecognized string falls back to UNKNOWN."""
    view = composition._build_gas_dna_view({"air_metering_strategy": "bogus"})
    assert view.air_metering_strategy == "UNKNOWN"
