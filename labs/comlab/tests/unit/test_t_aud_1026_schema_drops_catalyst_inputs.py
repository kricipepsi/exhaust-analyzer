"""T-AUD-1026: COMLab gas and OBD payload schemas drop the three unread catalyst inputs.

None of ``pre_post_cat_hc_delta_ppm``, ``pre_post_cat_co_delta_pct`` or
``mode06_catalyst_margin_pct`` is declared on ``GasLabPayload`` or
``OBDLiveDataPayload``.

Tags: NEW — fails on BASE before R1 removes the three fields.
"""

from __future__ import annotations

import pytest

from comlab.schemas.ingestion import GasLabPayload, OBDLiveDataPayload

_DROPPED_CATALYST_INPUTS = (
    "pre_post_cat_hc_delta_ppm",
    "pre_post_cat_co_delta_pct",
    "mode06_catalyst_margin_pct",
)


@pytest.mark.parametrize("field_name", _DROPPED_CATALYST_INPUTS)
def test_dropped_catalyst_input_absent_from_comlab_schemas(field_name: str) -> None:
    """NEW: none of the three unread catalyst names is in GasLabPayload or OBDLiveDataPayload."""
    assert field_name not in GasLabPayload.model_fields
    assert field_name not in OBDLiveDataPayload.model_fields
