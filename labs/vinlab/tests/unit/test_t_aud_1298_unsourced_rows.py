"""T-AUD-1298: regression tests for deleted unsourced VIN map rows (G2).

Closes T-AUD-1214, T-AUD-1215 and T-AUD-1216 by asserting that the four
contradicted rows deleted from ``vds_engine_map.csv`` and ``wmi.csv`` no longer
fabricate an engine or make.
"""

from __future__ import annotations

import pytest

from vinlab import VINDecodeError, decode


@pytest.mark.parametrize(
    ("vin", "expected_make", "expected_year"),
    [
        ("JF1GD70635L506644", "Subaru", 2005),
        ("1C3ACB6K08N292221", "CHRYSLER", 2008),
        ("1C3ACB6B08N123456", "CHRYSLER", 2008),
    ],
)
def test_deleted_vds_engine_rows_decode_none(
    vin: str, expected_make: str, expected_year: int
) -> None:
    """T-AUD-1298: deleted vds_engine_map.csv rows must decode with NONE confidence.

    Registry figures (OPSI vehicle registry): SUBARU GD706 is EJ25, 2,457 cc
    (map claimed EJ20 2.0 L); CHRYSLER ACB6K and ACB6B are 2,360 cc (map
    claimed 3.7 L four-cylinder). Make and year are retained with no engine.
    """
    dna = decode(vin)
    assert dna.confidence.value == "NONE"
    assert dna.make == expected_make
    assert dna.model_year == expected_year


def test_deleted_wmi_000_row_raises_vin_decode_error() -> None:
    """T-AUD-1298: placeholder WMI 000 must raise VINDecodeError.

    Registry figure (OPSI vehicle registry): WMI 000 is a placeholder used by
    many makes (including a 1979 Fiat 127), not Volkswagen (map claimed
    VOLKSWAGEN).
    """
    with pytest.raises(VINDecodeError):
        decode("000000127A2819095")
