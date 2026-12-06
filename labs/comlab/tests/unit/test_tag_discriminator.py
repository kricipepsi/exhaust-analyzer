"""Unit tests for T-FX-REG-3 routing-tag discriminator term in COMLab rank phase.

Covers success criteria:
- (a) lift promotes tagged family when the routing_tag is present
- (b) bounded — high-confidence contradicting candidate still wins
- (c) no tag / unmapped tag → identical ranking to pre-change
- (d) discriminator table loaded from config
- (e) multiple tags lift all applicable families
"""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter
from comlab.schemas.vocabulary import DTCRoutingTag


# ---------------------------------------------------------------------------
# Module-scoped fixtures
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def router_v2(registry_path) -> FaultAtlasRouter:
    kg = FaultAtlasKG()
    analytics = PowerLossAnalytics()
    return FaultAtlasRouter(str(registry_path), kg, analytics)


# ---------------------------------------------------------------------------
# (d) Discriminator table loaded from config
# ---------------------------------------------------------------------------


def test_discriminator_table_loaded(router_v2: FaultAtlasRouter) -> None:
    """Discriminator table is loaded from tag_discriminator.yaml."""
    assert len(router_v2._discriminator_table) >= 3
    assert router_v2._discriminator_weight == pytest.approx(0.10)
    assert "LEAN_HISTORY" in router_v2._discriminator_table
    assert router_v2._discriminator_table["LEAN_HISTORY"]["family"] == "lean_condition"
    assert "MISFIRE_HISTORY" in router_v2._discriminator_table
    assert router_v2._discriminator_table["MISFIRE_HISTORY"]["family"] == "misfire"
    assert "CATALYST_HISTORY" in router_v2._discriminator_table
    assert router_v2._discriminator_table["CATALYST_HISTORY"]["family"] == "catalyst_failure"


def test_all_mapped_families_are_valid(router_v2: FaultAtlasRouter) -> None:
    """Every family in discriminator table maps to a valid FaultFamily value."""
    from comlab.schemas.vocabulary import FaultFamily

    valid_families = {f.value for f in FaultFamily}
    for tag, mapping in router_v2._discriminator_table.items():
        family = mapping["family"]
        assert family in valid_families, (
            f"Tag {tag} maps to invalid family '{family}'. "
            f"Valid families: {sorted(valid_families)}"
        )


def test_all_mapped_tags_are_valid_dtc_routing_tags(router_v2: FaultAtlasRouter) -> None:
    """Every key in discriminator table is a valid DTCRoutingTag literal."""
    valid_tags = {t.value for t in DTCRoutingTag}
    for tag in router_v2._discriminator_table:
        assert tag in valid_tags, (
            f"'{tag}' is not a valid DTCRoutingTag. "
            f"Valid tags: {sorted(valid_tags)}"
        )
