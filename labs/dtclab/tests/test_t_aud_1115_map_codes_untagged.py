"""T-AUD-1115: a MAP sensor code (P0105-P0109) is no evidence of a lean mixture, so it carries no routing tag.

Tags: NEW fails on the base, PIN passes on both.
"""

from pathlib import Path

import dtclab
import pytest
from dtclab.core.routing_tag_mapper import RoutingTagMapper

_MAPPER = RoutingTagMapper(Path(dtclab.__file__).parent / "config" / "routing_tag_map.yaml", None)


@pytest.mark.parametrize("code", ["P0105", "P0106", "P0107", "P0108", "P0109"])
def test_map_sensor_code_has_no_tag(code: str) -> None:  # NEW
    assert _MAPPER.map([code]) == []


@pytest.mark.parametrize("code", ["P0104", "P0110", "P0171"])
def test_neighbours_keep_the_lean_tag(code: str) -> None:  # PIN
    assert [t.value for t in _MAPPER.map([code])] == ["LEAN_HISTORY"]
