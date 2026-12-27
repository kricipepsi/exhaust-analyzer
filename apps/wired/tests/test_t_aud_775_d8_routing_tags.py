"""T-AUD-775 D8: the registry ``DTCRoutingTag`` holds exactly DTCLab's routing tags (cross-lab pin; moved to wired by T-AUD-1366)."""

from __future__ import annotations

from dtclab.schemas.vocabulary import DTCRoutingTag as DtcLabTag

from registry.schema_v2 import DTCRoutingTag


def test_registry_routing_tags_equal_dtclab() -> None:
    registry = {t.value for t in DTCRoutingTag}
    dtclab = {t.value for t in DtcLabTag}
    assert registry == dtclab, (
        f"extra={sorted(registry - dtclab)} missing={sorted(dtclab - registry)}"
    )
