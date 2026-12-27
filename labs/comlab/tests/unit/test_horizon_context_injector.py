"""Unit tests for HorizonContextInjector — v1 rewritten interface.

Covers: mask loading and VIN-parsing removal.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

import pytest

from comlab.core.horizon_context_injector import HorizonContextInjector
from comlab.schemas.vocabulary import Horizon


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_MASKS_YAML = """
version: "0.1.0"
horizons:
  HORIZON_LEGACY:
    routing_rigor: LOW_PERMISSIVE
  HORIZON_ADAPTIVE:
    routing_rigor: MEDIUM
  HORIZON_MODERN:
    routing_rigor: STRICT_HIGH
"""


@pytest.fixture
def masks_yaml_path():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write(_MASKS_YAML)
    yield f.name
    Path(f.name).unlink()


# ---------------------------------------------------------------------------
# mask loading
# ---------------------------------------------------------------------------

class TestMaskLoading:
    def test_legacy_still_loads_era_mask(self, masks_yaml_path):
        """T-FX-PURGE-1: in-scope parity — LEGACY unchanged."""
        injector = HorizonContextInjector(masks_yaml_path)

        mask = injector._load_masks()["horizons"][Horizon.LEGACY.value]

        assert mask["routing_rigor"] == "LOW_PERMISSIVE"

    def test_adaptive_still_loads_era_mask(self, masks_yaml_path):
        """T-FX-PURGE-1: in-scope parity — ADAPTIVE unchanged."""
        injector = HorizonContextInjector(masks_yaml_path)

        mask = injector._load_masks()["horizons"][Horizon.ADAPTIVE.value]

        assert mask["routing_rigor"] == "MEDIUM"


# ---------------------------------------------------------------------------
# VIN parsing removed
# ---------------------------------------------------------------------------

class TestVinParsingRemoved:
    def test_parse_vin_dna_not_present(self):
        assert not hasattr(HorizonContextInjector, "parse_vin_dna")

    def test_resolve_horizon_vin_not_present(self):
        assert not hasattr(HorizonContextInjector, "resolve_horizon")

    def test_vin_regex_not_present(self):
        assert not hasattr(HorizonContextInjector, "_VIN_REGEX")

    def test_vin_metadata_not_importable(self):
        import comlab.core.horizon_context_injector as hci
        assert "VinMetadata" not in dir(hci)


# ---------------------------------------------------------------------------
# T-FX-PURGE-5 — live era config assertions
# ---------------------------------------------------------------------------

class TestModernEraConfigPURGE5:
    """T-FX-PURGE-5: era config guards — MODERN rule_pack absent,
    MODERN-only activate_nodes stripped, in-scope parity confirmed."""

    def test_modern_has_no_rule_pack_key(self, era_masks_path):
        import yaml
        with open(era_masks_path) as f:
            config = yaml.safe_load(f)
        modern = config["horizons"]["HORIZON_MODERN"]
        assert "rule_pack" not in modern, (
            "MODERN rule_pack must be absent — re-adding it re-enables "
            "PURGE-2-deactivated MODERN-only scoring rules"
        )

    def test_modern_activate_nodes_excludes_stripped_nodes(self, era_masks_path):
        import yaml
        with open(era_masks_path) as f:
            config = yaml.safe_load(f)
        modern_activate = config["horizons"]["HORIZON_MODERN"].get("activate_nodes", [])
        assert "gdi_hpfp_seal_integrity" not in modern_activate
        assert "ecu_perception_logic_inversion" not in modern_activate

    def test_modern_activate_nodes_is_catalyst_only(self, era_masks_path):
        import yaml
        with open(era_masks_path) as f:
            config = yaml.safe_load(f)
        assert config["horizons"]["HORIZON_MODERN"]["activate_nodes"] == [
            "catalyst_oxygen_storage_capacity"
        ]

    def test_legacy_has_rule_pack(self, era_masks_path):
        import yaml
        with open(era_masks_path) as f:
            config = yaml.safe_load(f)
        assert config["horizons"]["HORIZON_LEGACY"]["rule_pack"] == "era_1_mechanical_rules"

    def test_adaptive_has_rule_pack(self, era_masks_path):
        import yaml
        with open(era_masks_path) as f:
            config = yaml.safe_load(f)
        assert config["horizons"]["HORIZON_ADAPTIVE"]["rule_pack"] == "era_2_electronic_overdrive_rules"

    def test_legacy_deactivates_gdi_hpfp_node(self, era_masks_path):
        import yaml
        with open(era_masks_path) as f:
            config = yaml.safe_load(f)
        assert "gdi_hpfp_seal_integrity" in config["horizons"]["HORIZON_LEGACY"]["deactivate_nodes"]
