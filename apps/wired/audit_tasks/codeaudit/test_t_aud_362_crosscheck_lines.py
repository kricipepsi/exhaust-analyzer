"""T-AUD-362: the crosscheck `line` column follows the claims (R3 check, R2 resync update)."""
from __future__ import annotations

from pathlib import Path

import check_code_claims
import resync_register

HEADER = "claim_id,file,line,quantity,code_value,unit,condition,wiki_claim,wiki_value,closing_status,verdict,note\n"
ROWS = [
    'CK0002,labs/comlab/comlab/a.py,166,vacuum leak ΔTrim,≤ -10.0,%,"low idle → stress idle, MAF",CW0429,≤ −10,,MATCH,x\n',
    "CK0003,labs/comlab/comlab/a.py,167,fuel ΔTrim,≥ +10.0,%,low idle,CW0431,≥ +10,,MATCH,y\n",
    "RK0001,labs/obdlab/obdlab/b.py,12,rpm,700,rpm,idle,OW0001,700,,MATCH,z\n",
]


def _write(p: Path, rows: list[str]) -> None:
    p.write_bytes((HEADER + "".join(rows)).encode("utf-8"))


def test_r3_reports_drifted_line_and_passes_synced(tmp_path: Path) -> None:
    _write(tmp_path / "crosscheck_comlab.csv", ROWS)
    by_id = {"CK0002": {"line": "170"}, "CK0003": {"line": "167"}}
    errors = check_code_claims.crosscheck_errors(tmp_path, "CK", by_id)
    assert errors == ["ERROR crosscheck crosscheck_comlab.csv CK0002: line 166, claims line 170"]
    by_id["CK0002"]["line"] = "166"
    assert check_code_claims.crosscheck_errors(tmp_path, "CK", by_id) == []
    # a row of another prefix, or a claim in no claims file, is not an error here
    assert check_code_claims.crosscheck_errors(tmp_path, "RK", {}) == []


def test_r2_moves_rekeyed_line_and_keeps_other_rows(tmp_path: Path) -> None:
    p = tmp_path / "crosscheck_comlab.csv"
    _write(p, ROWS)
    other = tmp_path / "crosscheck_obdlab.csv"
    _write(other, ROWS[2:])
    before_other = other.read_bytes()
    assert resync_register.sync_crosscheck(tmp_path, {"CK0002": 170}, apply=False) == 1
    assert p.read_bytes() == (HEADER + "".join(ROWS)).encode("utf-8")  # dry run writes nothing
    assert resync_register.sync_crosscheck(tmp_path, {"CK0002": 170, "CK0003": 167}, apply=True) == 1
    want = HEADER + ROWS[0].replace(",166,", ",170,", 1) + ROWS[1] + ROWS[2]
    assert p.read_bytes() == want.encode("utf-8")
    assert other.read_bytes() == before_other


def test_r2_edits_line_cell_in_place_when_csv_does_not_round_trip(tmp_path: Path) -> None:
    p = tmp_path / "crosscheck_comlab.csv"
    rows = [ROWS[0], '"CK0003",labs/comlab/comlab/a.py,167,fuel,"10",%,idle,CW0431,10,,MATCH,y\n']
    _write(p, rows)  # the needless quotes do not survive a csv.DictWriter round trip
    assert resync_register.sync_crosscheck(tmp_path, {"CK0002": 9, "CK0003": 168}, apply=True) == 2
    want = HEADER + rows[0].replace(",166,", ",9,", 1) + rows[1].replace(",167,", ",168,", 1)
    assert p.read_bytes() == want.encode("utf-8")
