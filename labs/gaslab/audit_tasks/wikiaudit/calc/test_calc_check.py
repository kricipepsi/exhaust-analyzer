"""R6 tests for calc_check.py (T-AUD-633)."""

from __future__ import annotations

import pytest

from calc_check import build, check, group, load_calc, parse_value, render

CALC = load_calc()


@pytest.mark.parametrize(
    ("text", "gas", "expected"),
    [
        ("300–500", "hc", (300.0, 500.0)),
        ("< 0.5", "co", (0.0, 0.5)),
        ("> 2", "co", (2.0, 4.0)),
        ("≈ 0", "co", (0.0, 0.1)),
        ("0.95–0.97", "lambda", (0.95, 0.97)),
        ("1.0 – 2.5", "lambda", (1.0, 2.5)),
    ],
)
def test_parse_value(text: str, gas: str, expected: tuple[float, float]) -> None:
    assert parse_value(text, gas) == pytest.approx(expected)


def test_parse_value_rejects_free_text() -> None:
    with pytest.raises(ValueError):
        parse_value("low", "co")


def test_c1_pass_worn_seal() -> None:
    gases = {"co": (0.0, 0.5), "co2": (12.5, 13.5), "o2": (0.0, 0.5), "hc": (300.0, 500.0), "lambda": (0.99, 1.01)}
    res = check(gases, CALC)
    assert res["c1"] == "PASS"
    assert res["computed_lambda"] == "0.961..1.013"
    assert res["verdict"] == "PASS"


def test_coolant_box_c1_with_co2_raise() -> None:
    # Correction C4: CO2 lo 0 is raised to 0.1 for the corners; computed 0.008..53.898 overlaps 0.97..2.53.
    gases = {"co": (0.0, 0.5), "co2": (0.0, 12.0), "o2": (0.0, 22.0), "hc": (300.0, 20000.0), "lambda": (1.0, 2.5)}
    res = check(gases, CALC)
    assert res["c1"] == "PASS"
    assert res["computed_lambda"] == "0.008..53.898"
    assert "CO2 lo raised to 0.1 for C1" in res["reason"]
    assert (res["c2"], res["c3"], res["c4"]) == ("PASS", "-", "-")
    assert res["verdict"] == "PASS"


def test_c2_flag_carbon_ceiling() -> None:
    gases = {"co": parse_value("2", "co"), "co2": parse_value("15", "co2")}
    res = check(gases, CALC)
    assert res["c2"] == "FLAG"
    assert res["verdict"] == "FLAG"
    assert "C2:" in res["reason"] and "16.8" in res["reason"]


def test_c3_flag_lean_without_oxygen() -> None:
    res = check({"lambda": (1.05, 1.10), "o2": (0.0, 0.2)}, CALC)
    assert res["c3"] == "FLAG"
    assert res["verdict"] == "FLAG"
    assert "C3:" in res["reason"]


def test_c4_pass_rich_co_band() -> None:
    res = check({"lambda": (0.95, 0.97), "co": (0.8, 1.2)}, CALC)
    assert res["c4"] == "PASS"
    assert res["verdict"] == "PASS"


def _row(cid: str, file: str, line: str, quantity: str, value: str, unit: str, cond: str = "fault X") -> dict[str, str]:
    return {"claim_id": cid, "file": file, "line": line, "quantity": quantity, "value": value, "unit": unit,
            "condition": cond, "class": "THRESHOLD"}


def test_group_keys_filters_and_ids() -> None:
    rows = [
        _row("A1", "wiki/a.md", "5", "CO", "0.5", "% vol"),
        _row("A2", "wiki/a.md", "5", "NOx", "800", "ppm"),          # C2: NOx counts toward 2 gases
        _row("A3", "wiki/a.md", "9", "O2 sensor voltage", "0.45", "V"),  # unit filter
        _row("A4", "wiki/a.md", "9", "CO2", "14", "% vol"),          # alone after the filter: no vector
        _row("O1", "gas_lab_ontology.yaml", "20", "CO2", "12", "% vol"),
        _row("O2", "gas_lab_ontology.yaml", "24", "O2", "< 0.5", "% vol"),  # ontology: key ignores line
    ]
    vecs = group({"reg/x_claims.csv": rows})
    assert [(v.vector_id, v.line, v.claim_ids) for v in vecs] == [
        ("V0001", 5, ["A1", "A2"]),
        ("V0002", 20, ["O1", "O2"]),
    ]


def test_unparsed_value_is_not_calculable_and_text_is_lf() -> None:
    rows = [
        _row("B1", "wiki/b.md", "3", "lambda", "low", "-"),
        _row("B2", "wiki/b.md", "3", "CO", "0.5", "% vol"),
    ]
    report = build({"reg/y_claims.csv": rows}, CALC)
    assert report[0]["verdict"] == "NOT_CALCULABLE"
    assert "B1" in report[0]["reason"] and "low" in report[0]["reason"]
    text = render(report)
    assert "\r" not in text and text.startswith("vector_id,register,file,line,condition,claim_ids,")
