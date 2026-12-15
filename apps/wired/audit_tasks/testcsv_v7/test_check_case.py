"""Tests for check_case.py (T-AUD-937): one PASS and one FAIL fixture per R2 check.

Every expected value is derived by hand in the comment above its fixture.
Run from this directory: PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q test_check_case.py
"""

from __future__ import annotations

from pathlib import Path

import check_case
import pytest
from check_case import check_row, format_line


def _row(**cells: str) -> dict[str, str]:
    """A row with every checked column blank, then the given cells."""
    row = {col: "" for col in check_case.ALL_COLUMNS}
    row["case_id"] = "T-1"
    row.update(cells)
    return row


def _status(row: dict[str, str], name: str) -> tuple[str, str]:
    by_name = {n: (s, d) for n, s, d in check_row(row)}
    return by_name[name]


# GOOD idle set: hc 100 ppm, co 0.5 %, co2 14.5 %, o2 0.5 %, nox 50 ppm.
# GasReading bounds: 0<=100<=20000, 0<=0.5<=15, 0<=14.5<=22, 0<=0.5<=22, 0<=50<=5000 -> no ValueError.
# Brettschneider (Hcv 1.7261, OCV 0.0175, HC_FACTOR 0.0006):
#   hc_equiv = 100 * 0.0006 = 0.06; carbon_sum = 14.5 + 0.5 + 0.06 = 15.06
#   water_shift = 3.5*14.5 / (3.5*14.5 + 0.5) = 50.75 / 51.25 = 0.990244
#   water_term = (1.7261/4 * 0.990244 - 0.0175/2) * (14.5 + 0.5) = (0.427315 - 0.00875) * 15 = 6.278475
#   numerator = 14.5 + 0.5/2 + 0.5 + 6.278475 = 21.528475
#   denominator = (1 + 0.431525 - 0.00875) * 15.06 = 1.422775 * 15.06 = 21.426992
#   lambda_4gas = 21.528475 / 21.426992 = 1.004736
#   nox term = (50 / 1e6) * 0.5 / ((0.5 + 14.5 + 0.5) / 100) = 25e-6 / 0.155 = 0.000161
#   lambda_chem = 1.004898 -> "1.005"
GOOD = {"hc": "100", "co": "0.5", "co2": "14.5", "o2": "0.5", "nox": "50"}
GOOD_2500 = {f"{k}_2500": v for k, v in GOOD.items()}

# OBD set inside every OBDLab range: rpm 850 in 0-8000, ect 90 in -40-140, stft_b1 2.0 and ltft_b1 -3.0 in
# -100.0-99.22, obd_lambda 1.0 in 0.7-1.3. All four O_REQUIRED columns present.
OBD_OK = {"rpm": "850", "ect": "90", "stft_b1": "2.0", "ltft_b1": "-3.0", "obd_lambda": "1.0"}


def test_lambda_chem_matches_hand_value() -> None:
    from gaslab.brettschneider import lambda_chem
    from gaslab.contracts import GasReading

    assert lambda_chem(GasReading(hc=100, co=0.5, co2=14.5, o2=0.5, nox=50)) == pytest.approx(1.004898, abs=1e-6)


# --- 1. G_RANGE ---------------------------------------------------------------------------------------------------

# PASS: GOOD builds a GasReading (bounds above); lambda_analyser 1.0 lies in 0.5-2.0.
def test_g_range_pass() -> None:
    status, detail = _status(_row(**GOOD, lambda_analyser="1.0"), "G_RANGE")
    assert status == "PASS"
    assert "hc=100" in detail and "lambda_analyser=1" in detail


# FAIL: co 16.0 > 15.0 (GasReading co bound) -> ValueError "gas_co out of range: 16.0".
def test_g_range_fail_gas() -> None:
    status, detail = _status(_row(**{**GOOD, "co": "16.0"}), "G_RANGE")
    assert status == "FAIL"
    assert "gas_co out of range: 16.0" in detail


# FAIL: GOOD gases, lambda_analyser 2.5 > 2.0 (GasLabPayload.lambda_measured le).
def test_g_range_fail_lambda_analyser() -> None:
    status, detail = _status(_row(**GOOD, lambda_analyser="2.5"), "G_RANGE")
    assert status == "FAIL"
    assert "lambda_analyser=2.5" in detail


# ABSENT: nox blank -> 4-gas reading, GASLab takes none; the blank column is named.
def test_g_range_absent_names_blank() -> None:
    status, detail = _status(_row(**{**GOOD, "nox": ""}), "G_RANGE")
    assert status == "ABSENT"
    assert "nox" in detail


# --- 2. G_RANGE_2500 ----------------------------------------------------------------------------------------------

# PASS: GOOD values on the 2500 columns (same bounds); lambda_2500 1.0 in 0.5-2.0.
def test_g_range_2500_pass() -> None:
    assert _status(_row(**GOOD_2500, lambda_2500="1.0"), "G_RANGE_2500")[0] == "PASS"


# FAIL: hc_2500 25000 > 20000 (GasReading hc bound) -> ValueError "gas_hc out of range: 25000".
def test_g_range_2500_fail() -> None:
    status, detail = _status(_row(**{**GOOD_2500, "hc_2500": "25000"}), "G_RANGE_2500")
    assert status == "FAIL"
    assert "gas_hc out of range: 25000" in detail


# --- 3. G_VALIDITY ------------------------------------------------------------------------------------------------

# PASS: co+co2+o2 = 0.5 + 14.5 + 0.5 = 15.5, inside [14, 17.5] -> VALID; co+co2 = 15.0 > 6.0 dilution floor.
def test_g_validity_pass() -> None:
    status, detail = _status(_row(**GOOD), "G_VALIDITY")
    assert status == "PASS"
    assert detail == "VALID; co+co2+o2=0.5+14.5+0.5=15.5; co+co2=15"


# FAIL: co+co2+o2 = 0.2 + 5.0 + 0.5 = 5.7 < 14 -> INVALID (triangle gate).
def test_g_validity_fail() -> None:
    status, detail = _status(_row(**{**GOOD, "co": "0.2", "co2": "5.0"}), "G_VALIDITY")
    assert status == "FAIL"
    assert detail == "INVALID; co+co2+o2=0.2+5+0.5=5.7; co+co2=5.2"


# --- 4. G_LAMBDA --------------------------------------------------------------------------------------------------

# PASS: lambda_chem 1.004898 (GOOD derivation); |1.004898 - 1.000| = 0.004898 <= 0.05.
def test_g_lambda_pass() -> None:
    status, detail = _status(_row(**GOOD, lambda_analyser="1.000"), "G_LAMBDA")
    assert status == "PASS"
    assert "lambda_chem=1.005" in detail and "lambda_analyser=1.000" in detail and "diff=0.005" in detail


# FAIL: |1.004898 - 1.100| = 0.095102 > 0.05.
def test_g_lambda_fail() -> None:
    status, detail = _status(_row(**GOOD, lambda_analyser="1.100"), "G_LAMBDA")
    assert status == "FAIL"
    assert "diff=0.095" in detail


# ABSENT: lambda_analyser blank.
def test_g_lambda_absent() -> None:
    assert _status(_row(**GOOD), "G_LAMBDA")[0] == "ABSENT"


# --- 5. G_LAMBDA_2500 ---------------------------------------------------------------------------------------------

# PASS: GOOD on the 2500 set -> lambda_chem 1.004898; |1.004898 - 0.980| = 0.024898 <= 0.05.
def test_g_lambda_2500_pass() -> None:
    status, detail = _status(_row(**GOOD_2500, lambda_2500="0.980"), "G_LAMBDA_2500")
    assert status == "PASS"
    assert "diff=0.025" in detail


# FAIL: |1.004898 - 0.900| = 0.104898 > 0.05.
def test_g_lambda_2500_fail() -> None:
    status, detail = _status(_row(**GOOD_2500, lambda_2500="0.900"), "G_LAMBDA_2500")
    assert status == "FAIL"
    assert "diff=0.105" in detail


# --- 6. O_RANGE ---------------------------------------------------------------------------------------------------

# PASS: OBD_OK, every value inside its range (see OBD_OK).
def test_o_range_pass() -> None:
    assert _status(_row(**OBD_OK), "O_RANGE")[0] == "PASS"


# FAIL: ect 150 > 140 (OBDLivePayload.coolant_temp_c le).
def test_o_range_fail() -> None:
    status, detail = _status(_row(**{**OBD_OK, "ect": "150"}), "O_RANGE")
    assert status == "FAIL"
    assert "ect=150" in detail


# FAIL (v7): o2_upstream_voltage 1.5 > 1.275 V (_PID_MAX_VOLTAGE) with a NARROWBAND sensor.
def test_o_range_fail_upstream_narrowband() -> None:
    row = _row(**OBD_OK, o2_upstream_voltage="1.5", upstream_o2_type="NARROWBAND")
    status, detail = _status(row, "O_RANGE")
    assert status == "FAIL"
    assert "o2_upstream_voltage=1.5" in detail


# PASS (v7): the same 1.5 V with WIDEBAND_LINEAR is not a volts reading -> not checked (T-AUD-933).
def test_o_range_wideband_skips_upstream() -> None:
    row = _row(**OBD_OK, o2_upstream_voltage="1.5", upstream_o2_type="WIDEBAND_LINEAR")
    assert _status(row, "O_RANGE")[0] == "PASS"


# FAIL: maf "-" is present but not a number.
def test_o_range_fail_non_numeric() -> None:
    status, detail = _status(_row(**OBD_OK, maf="-"), "O_RANGE")
    assert status == "FAIL"
    assert "maf='-'" in detail


# --- 7. O_REQUIRED ------------------------------------------------------------------------------------------------

# PASS: OBD_OK holds rpm, ect, stft_b1, ltft_b1.
def test_o_required_pass() -> None:
    assert _status(_row(**OBD_OK), "O_REQUIRED")[0] == "PASS"


# FAIL: maf 5.0 present triggers the rule; rpm, ect, stft_b1, ltft_b1 all blank -> all four named.
def test_o_required_fail() -> None:
    status, detail = _status(_row(maf="5.0"), "O_REQUIRED")
    assert status == "FAIL"
    assert detail == "missing: rpm, ect, stft_b1, ltft_b1"


# --- 8. C_CRANK ---------------------------------------------------------------------------------------------------

# PASS: non_starter; hc 5000, co 0.2, co2 1.0, o2 19.0, nox 0 all inside GasReading bounds -> G_RANGE PASS;
# co+co2 = 0.2 + 1.0 = 1.2 <= 6.0 -> no running-engine carbon.
def test_c_crank_pass() -> None:
    row = _row(hc="5000", co="0.2", co2="1.0", o2="19.0", nox="0", primary_symptom="non_starter")
    status, detail = _status(row, "C_CRANK")
    assert status == "PASS"
    assert "co+co2=0.2+1=1.2" in detail


# FAIL: lean_no_start with GOOD gases: co+co2 = 0.5 + 14.5 = 15.0 > 6.0 -> running-engine carbon.
def test_c_crank_fail() -> None:
    status, detail = _status(_row(**GOOD, primary_symptom="lean_no_start"), "C_CRANK")
    assert status == "FAIL"
    assert "co+co2=0.5+14.5=15" in detail


# ABSENT: another symptom.
def test_c_crank_absent() -> None:
    assert _status(_row(**GOOD, primary_symptom="smoke"), "C_CRANK")[0] == "ABSENT"


# --- 9. C_NOFAULT -------------------------------------------------------------------------------------------------

# PASS: no_fault; GOOD -> G_VALIDITY VALID (15.5), G_LAMBDA diff 0.005; OBD_OK -> O_RANGE and O_REQUIRED PASS.
def test_c_nofault_pass() -> None:
    row = _row(**GOOD, **OBD_OK, lambda_analyser="1.000", expected_top_fault_family="no_fault")
    assert _status(row, "C_NOFAULT")[0] == "PASS"


# FAIL: no_fault with lambda_analyser 1.100 -> G_LAMBDA FAIL (diff 0.095) -> named.
def test_c_nofault_fail() -> None:
    row = _row(**GOOD, **OBD_OK, lambda_analyser="1.100", expected_top_fault_family="no_fault")
    status, detail = _status(row, "C_NOFAULT")
    assert status == "FAIL"
    assert detail == "no_fault; FAIL in G_LAMBDA"


# ABSENT: family misfire.
def test_c_nofault_absent() -> None:
    assert _status(_row(**GOOD, expected_top_fault_family="misfire"), "C_NOFAULT")[0] == "ABSENT"


# --- shape, format, CLI -------------------------------------------------------------------------------------------

def test_blank_row_all_absent_in_order() -> None:
    result = check_row(_row())
    assert [n for n, _, _ in result] == list(check_case.CHECK_NAMES)
    assert {s for _, s, _ in result} == {"ABSENT"}


# Golden field (R3): co+co2+o2 = 0.1 + 15.2 + 0.3 = 15.6 in [14, 17.5] -> VALID; co+co2 = 0.1 + 15.2 = 15.3 > 6.0.
def test_format_line_golden_field() -> None:
    row = _row(hc="100", co="0.1", co2="15.2", o2="0.3", nox="50", case_id="CSV-X")
    line = format_line("CSV-X", check_row(row))
    fields = line.split(" | ")
    assert fields[0] == "CSV-X"
    assert len(fields) == 10
    assert "G_VALIDITY=PASS (VALID; co+co2+o2=0.1+15.2+0.3=15.6; co+co2=15.3)" in fields


def _write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    cols = ["case_id", *GOOD]
    lines = [",".join(cols)] + [",".join(r.get(c, "") for c in cols) for r in rows]
    path.write_text("\ufeff" + "\n".join(lines) + "\n", encoding="utf-8")


def test_main_case_filter_and_missing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    csv_path = tmp_path / "v6.csv"
    _write_csv(csv_path, [{"case_id": "A", **GOOD}, {"case_id": "B", **GOOD}])
    assert check_case.main([str(csv_path), "--case", "B"]) == 0
    out = capsys.readouterr().out.splitlines()
    assert len(out) == 1 and out[0].startswith("B | G_RANGE=PASS")
    assert check_case.main([str(csv_path), "--case", "Z"]) == 2
    assert capsys.readouterr().out == ""


def test_main_error_row_exits_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    csv_path = tmp_path / "v6.csv"
    _write_csv(csv_path, [{"case_id": "A", **GOOD}])

    def boom(row: dict[str, str]) -> list[tuple[str, str, str]]:
        raise RuntimeError("boom")

    monkeypatch.setattr(check_case, "check_row", boom)
    assert check_case.main([str(csv_path)]) == 1
    assert capsys.readouterr().out.strip() == "A | ERROR (boom)"
