"""T-VINA-2: Mercedes-Benz and smart VINs with a numeric type code carry no year at position 10."""

import pytest

from vinlab.decoder import YearOutOfScopeError

TYPE_CODE_VINS = [
    "WDB1240261A102470",  # W124, type 124.026
    "WDD1690321J749046",  # W169, type 169.032
    "WDD1770441J098476",  # W177, type 177.044
    "VSA63823413020157",  # C6 real VIN, decoded 2001 before T-VINA-17
    "WDF63981313372460",  # registered 2008 (registry), T-VINA-17
    "WMX1903771A004607",  # registered 2016 (registry), T-VINA-17
    "4JG1631541A010177",  # digit form, registered 1998 (registry), T-VINA-17
    "VDB2010181F956777",  # registered 1993 (registry), T-VINA-17
]

NORTH_AMERICAN_VINS = [
    ("WDBSK74F75F093354", 2005),  # the year code 5
    ("WME01MC011H080963", 2001),  # smart, letters at 4-9: the year code 1
    ("4JGBF71EX7A107518", 2007),  # letters at 4-9: the year code 7, T-VINA-17
]


@pytest.mark.parametrize("vin", TYPE_CODE_VINS)
def test_type_code_vin_has_no_year(decoder, vin):
    # T-VINA-2 / T-VINA-17 guard + T-AUD-858 R2: no year at position 10 -> YearOutOfScopeError (basic mode).
    assert decoder._resolve_year(vin, {})[0] is None
    with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
        decoder.decode_vin_payload(vin)


@pytest.mark.parametrize("vin,year", NORTH_AMERICAN_VINS)
def test_north_american_form_keeps_the_year(decoder, vin, year):
    assert decoder.decode_vin_payload(vin).model_year == year


def test_north_american_form_code_l_without_vref_row_raises(decoder):
    # T-AUD-1331: letters at 4-9 keep the year code L, but 1990 or 2020 is not known (engine 103,983 not in vref.db)
    assert decoder._resolve_year("WDBED30DXLB097097", {})[0] == 1990
    with pytest.raises(YearOutOfScopeError, match="Unresolved model-year cycle"):
        decoder.decode_vin_payload("WDBED30DXLB097097")


def test_type_code_vin_with_other_position_10_has_no_year(decoder):
    # WDF44770323287218: digit form, "2" at position 10, first registered 2017 (registry), T-VINA-17
    # T-AUD-858 R2: unknown year -> YearOutOfScopeError (basic mode).
    assert decoder._resolve_year("WDF44770323287218", {})[0] is None
    with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
        decoder.decode_vin_payload("WDF44770323287218")


def test_other_wmis_keep_position_10(decoder):
    # VF7SA5FR8AW511081: Citroen, year code A (T-AUD-1299: VF1 position 10 is no year)
    assert decoder.decode_vin_payload("VF7SA5FR8AW511081").model_year == 2010


def test_type_code_set_is_the_measured_one():
    from vinlab.decoder import _TYPE_CODE_WMIS

    assert _TYPE_CODE_WMIS == frozenset(
        {"WDB", "WDC", "WDD", "WME", "W1K", "W1N", "VSA", "WDF", "WMX", "4JG", "VDB"}
    )


def test_numeric_positions_outside_the_set_keep_the_year(decoder):
    # WVW is not in the set, so digits at 4-9 do not suppress the year: code 2 is 2002
    assert decoder._resolve_year("WVW1234562A123456", {})[0] == 2002
