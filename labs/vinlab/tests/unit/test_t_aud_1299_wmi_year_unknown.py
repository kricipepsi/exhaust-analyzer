"""T-AUD-1299 (closes T-AUD-1211): position 10 is no model year on VF1, WF0 and UU1, nor on VF3/VF7 when it is a digit.

Registry measurement (OPSI petrol HIGH/PARTIAL decodes, recheck/scratch/simp_vinlab_20261226/neon_review.md G3): the
position-10 year was wrong on 87,948 of 110,055 VF1, 10,214 of 10,852 WF0, 6,962 of 7,038 UU1, 13,935 of 20,733 VF3-digit
and 10,282 of 18,090 VF7-digit decodes. These VINs now give year unknown, which H2 refuses (basic mode).
"""

from __future__ import annotations

import pytest

from vinlab import decode
from vinlab.decoder import YearOutOfScopeError


@pytest.mark.parametrize(
    "vin",
    [
        "VF1CB05CF25935016",
        "VF1357K0F17697151",
        "VF12R051560978004",
        "WF06XXGCC6JJ50859",
        "UU10SDCV559271298",
        "VF31CHDZ250889007",
    ],
)
def test_position_10_is_not_a_year(vin: str) -> None:
    with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
        decode(vin)


def test_vf7_letter_keeps_the_year() -> None:
    dna = decode("VF7SA5FR8AW511081")
    assert dna.model_year == 2010
    assert dna.confidence == "HIGH"
