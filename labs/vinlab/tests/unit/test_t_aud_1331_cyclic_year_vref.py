"""T-AUD-1331: a year code L-T (1990-1996 or 2020-2026) holds only when an applied vref.db row covers the year."""

import pytest

from vinlab import YearOutOfScopeError

UNRESOLVED = [
    "LSJA24U96PN032073",  # MG, code P, no engine-map row
    "WAUZZZ8GZNA003486",  # Audi, code N, engine-map row below the 0.50 share
    "KMHBF31SPMU250917",  # Hyundai, code M, engine not in vref.db
    "3C4NJCBH0LT120685",  # Jeep, code L, vref.db row outside its window
]


@pytest.mark.parametrize("vin", UNRESOLVED)
def test_cyclic_code_without_applied_row_raises(decoder, vin):
    with pytest.raises(YearOutOfScopeError, match="Unresolved model-year cycle"):
        decoder.decode_vin_payload(vin)


@pytest.mark.parametrize("vin,year", [
    ("WBAEG2316NCB74159", 1992),  # BMW, code N, M70 row 1987-1995
    ("JF1GF4LJ4TG037343", 1996),  # Subaru, code T, the last cyclic code
])
def test_cyclic_code_inside_the_row_window_keeps_the_year(decoder, vin, year):
    assert decoder.decode_vin_payload(vin).model_year == year


@pytest.mark.parametrize("vin,year", [
    ("VF7SA5FR8AW511081", 2010),  # Citroen, code A
    ("KMHJG21RPVU047784", 1997),  # Hyundai, code V, the first code after T
    ("JF1GD70635L506644", 2005),  # Subaru, code 5, no engine-map row
])
def test_code_outside_l_to_t_is_unchanged(decoder, vin, year):
    assert decoder.decode_vin_payload(vin).model_year == year
