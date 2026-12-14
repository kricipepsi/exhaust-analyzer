r"""T-AUD-822 (T-AUD-671 D9): the catalyst-damage misfire pattern covers P0300-P0312 only.

Wiki MISFIRE_HISTORY = P0300-P0312 (comlab/config/tag_discriminator.yaml).
Mutant: `P03\d\d`; P0320 matches and test_out_of_range_codes_do_not_match fails.
"""

from __future__ import annotations

import pytest

from comlab.core.fault_atlas_router import _P030X_RE


@pytest.mark.parametrize("code", ["P0300", "P0309", "P0310", "P0312"])
def test_misfire_codes_match(code):
    assert _P030X_RE.match(code)


@pytest.mark.parametrize("code", ["P0313", "P0320"])
def test_out_of_range_codes_do_not_match(code):
    assert _P030X_RE.match(code) is None
