"""T-AUD-85 (fix plan G8, ruling T-AUD-84): MW-001 (worn piston rings) scores low O2, not high O2.

Oil burning keeps O2 low (wiki W0589: O2 < 0.5 % at idle); a high-O2 reading is a misfire or lean signature.
"""

import json
import pathlib

RULES = (
    pathlib.Path(__file__).resolve().parent.parent / "rules" / "mechanical_wear.json"
)


def _mw001_o2_rows() -> list[dict]:
    data = json.loads(RULES.read_text(encoding="utf-8"))
    rule = next(r for r in data["rules"] if r["rule_id"] == "MW-001")
    rows = [e for key, ev in rule.items() if key.endswith("_evidence") for e in ev]
    return [e for e in rows if e.get("pid") == "o2"]


def test_mw001_o2_row_scores_low_o2() -> None:
    rows = _mw001_o2_rows()
    assert len(rows) == 1
    assert (rows[0]["operator"], rows[0]["value"], rows[0]["tier"]) == (
        "le",
        0.5,
        "SUGGESTIVE",
    )
