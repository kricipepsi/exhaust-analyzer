"""T-AUD-767: an int too large for float on a raw OBD channel gives OBD_INPUT_OUT_OF_RANGE, never OverflowError."""

from __future__ import annotations

from wired import composition as wc


def test_huge_int_raw_channel_is_out_of_range() -> None:
    res = wc._out_of_range_input({"catalyst_index_ratio": 10**400})
    assert res is not None
    assert res[0] == "OBD_INPUT_OUT_OF_RANGE"
    assert "catalyst_index_ratio" in res[1]


def test_huge_int_wideband_is_out_of_range() -> None:
    res = wc._out_of_range_input({"pid_wideband_equivalence_ratio": 10**400})
    assert res is not None
    assert res[0] == "OBD_INPUT_OUT_OF_RANGE"
