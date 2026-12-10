"""Unit tests for vinlab.overlay.cylinder_heuristic — T-VL-7."""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest

from vinlab.overlay.cylinder_heuristic import infer_cylinder

# ---------------------------------------------------------------------------
# Brand-specific rule tests — source: T-VL-7 success criteria
# ---------------------------------------------------------------------------


def test_bmw_n52b25():
    hint = infer_cylinder("N52B25", 2.5, "BMW")
    assert hint.count == 6
    assert hint.config == "I6"
    assert hint.source == "brand_rule"


def test_hyundai_g4ke():
    hint = infer_cylinder("G4KE", 2.4, "HYUNDAI")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "brand_rule"


def test_honda_k20a():
    hint = infer_cylinder("K20A", 2.0, "HONDA")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "brand_rule"


def test_toyota_1gr_fe():
    hint = infer_cylinder("1GR-FE", 4.0, "TOYOTA")
    assert hint.count == 6
    assert hint.config == "V6"
    assert hint.source == "brand_rule"


def test_subaru_ej20():
    hint = infer_cylinder("EJ20", 2.0, "SUBARU")
    assert hint.count == 4
    assert hint.config == "BOXER_4"
    assert hint.source == "brand_rule"


def test_volvo_b5254t():
    hint = infer_cylinder("B5254T", 2.5, "VOLVO")
    assert hint.count == 5
    assert hint.config == "I5"
    assert hint.induction == "TURBOCHARGED"
    assert hint.source == "brand_rule"


def test_mitsubishi_4g93():
    hint = infer_cylinder("4G93", 1.8, "MITSUBISHI")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "brand_rule"


def test_mazda_b6():
    hint = infer_cylinder("B6", 1.6, "MAZDA")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "brand_rule"


# ---------------------------------------------------------------------------
# Displacement fallback tests — source: T-VL-7 task spec
# ---------------------------------------------------------------------------


def test_disp_fallback_1_0l():
    hint = infer_cylinder("UNKNOWN_CODE", 1.0, "UNKNOWN")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "disp_fallback"


def test_disp_fallback_2_0l():
    hint = infer_cylinder("UNKNOWN_CODE", 2.0, "UNKNOWN")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "disp_fallback"


def test_disp_fallback_3_0l():
    hint = infer_cylinder("UNKNOWN_CODE", 3.0, "UNKNOWN")
    assert hint.count == 6
    assert hint.config == "V6"
    assert hint.source == "disp_fallback"


def test_disp_fallback_4_5l():
    hint = infer_cylinder("UNKNOWN_CODE", 4.5, "UNKNOWN")
    assert hint.count == 8
    assert hint.config == "V8"
    assert hint.source == "disp_fallback"


# ---------------------------------------------------------------------------
# Edge-case / coverage tests
# ---------------------------------------------------------------------------


def test_empty_code_uses_disp_fallback():
    hint = infer_cylinder("", 2.0, "BMW")
    assert hint.count == 4
    assert hint.source == "disp_fallback"


def test_none_code_uses_disp_fallback():
    hint = infer_cylinder("", 3.0, "TOYOTA")  # empty str (contract: caller passes "")
    assert hint.count == 6
    assert hint.source == "disp_fallback"


def test_unresolved_returns_zero():
    hint = infer_cylinder("XYZ_WEIRD", 0.0, "UNKNOWN")
    assert hint.count == 0
    assert hint.source == "unresolved"


def test_bmw_n20_turbo():
    hint = infer_cylinder("N20B20", 2.0, "BMW")
    assert hint.count == 4
    assert hint.config == "I4"
    # N20 is not a turbo family per the spec


def test_bmw_n55_turbo():
    hint = infer_cylinder("N55B30", 3.0, "BMW")
    assert hint.count == 6
    assert hint.config == "I6"
    assert hint.induction == "TURBOCHARGED"


def test_volvo_b4204t():
    hint = infer_cylinder("B4204T", 2.0, "VOLVO")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.induction == "TURBOCHARGED"


def test_volvo_no_t_na():
    hint = infer_cylinder("B4204S", 2.0, "VOLVO")
    assert hint.count == 4
    assert hint.induction == "NATURALLY_ASPIRATED"


def test_nissan_vq_v6():
    hint = infer_cylinder("VQ35DE", 3.5, "NISSAN")
    assert hint.count == 6
    assert hint.config == "V6"


def test_mitsubishi_6g_v6():
    hint = infer_cylinder("6G72", 3.0, "MITSUBISHI")
    assert hint.count == 6
    assert hint.config == "V6"


def test_subaru_ez_boxer6():
    hint = infer_cylinder("EZ30", 3.0, "SUBARU")
    assert hint.count == 6
    assert hint.config == "BOXER_6"


def test_toyota_uz_v8():
    hint = infer_cylinder("1UZ-FE", 4.0, "TOYOTA")
    assert hint.count == 8
    assert hint.config == "V8"


def test_toyota_az_i4():
    hint = infer_cylinder("2AZ-FE", 2.4, "TOYOTA")
    assert hint.count == 4
    assert hint.config == "I4"


def test_mercedes_m271():
    hint = infer_cylinder("M271.940", 1.8, "MERCEDES")
    assert hint.count == 4
    assert hint.config == "I4"


def test_mercedes_m112():
    hint = infer_cylinder("M112.970", 3.2, "MERCEDES-BENZ")
    assert hint.count == 6
    assert hint.config == "V6"


def test_kia_g4fa():
    hint = infer_cylinder("G4FA", 1.4, "KIA")
    assert hint.count == 4
    assert hint.config == "I4"


def test_renault_k4m():
    hint = infer_cylinder("K4M-700", 1.6, "RENAULT")
    assert hint.count == 4
    assert hint.config == "I4"


def test_subaru_fa20():
    hint = infer_cylinder("FA20", 2.0, "SUBARU")
    assert hint.count == 4
    assert hint.config == "BOXER_4"


def test_disp_fallback_5_5l():
    hint = infer_cylinder("BIG_BLOCK", 5.5, "UNKNOWN")
    assert hint.count == 8
    assert hint.config == "V8"
    assert hint.source == "disp_fallback"


def test_disp_fallback_zero():
    hint = infer_cylinder("", 0.0, "UNKNOWN")
    assert hint.count == 0
    assert hint.source == "unresolved"


def test_skoda_dispatches_vw_audi():
    hint = infer_cylinder("BSE", 1.6, "SKODA")
    assert hint.count == 4
    assert hint.config == "I4"
    assert hint.source == "brand_rule"


def test_seat_dispatches_vw_audi():
    hint = infer_cylinder("CGPA", 1.2, "SEAT")
    assert hint.count == 3
    assert hint.config == "I3"


def test_bmw_m62_v8():
    hint = infer_cylinder("M62B44", 4.4, "BMW")
    assert hint.count == 8
    assert hint.config == "V8"


def test_bmw_b48():
    hint = infer_cylinder("B48B20", 2.0, "BMW")
    assert hint.count == 4
    assert hint.config == "I4"


def test_bmw_simple_rule_4cyl():
    hint = infer_cylinder("184S1", 1.8, "BMW")
    assert hint.count == 4
    assert hint.config == "I4"


def test_bmw_simple_rule_6cyl():
    hint = infer_cylinder("256S1", 2.5, "BMW")
    assert hint.count == 6
    assert hint.config == "I6"


def test_psa_xu_family():
    hint = infer_cylinder("XU10J4", 2.0, "PEUGEOT")
    assert hint.count == 4
    assert hint.config == "I4"


# T-AUD-213: PSA ES9 / ESX 3.0 L V6 family
def test_psa_es_family():
    hint = infer_cylinder("ES9J4S", 3.0, "CITROEN")
    assert hint.count == 6
    assert hint.config == "V6"


def test_psa_esx_v6():
    hint = infer_cylinder("ESXK", 2.9, "PEUGEOT")
    assert hint.count == 6
    assert hint.config == "V6"


def test_psa_ew_still_i4():
    hint = infer_cylinder("EW10J4", 2.0, "PEUGEOT")
    assert hint.count == 4
    assert hint.config == "I4"


def test_psa_ep_still_i4():
    hint = infer_cylinder("EP6C", 1.6, "CITROEN")
    assert hint.count == 4
    assert hint.config == "I4"


def test_audi_as_vw_group():
    hint = infer_cylinder("CDL", 2.0, "AUDI")
    assert hint.count == 4
    assert hint.config == "I4"


def test_nissan_ga_i4():
    hint = infer_cylinder("GA16DE", 1.6, "NISSAN")
    assert hint.count == 4
    assert hint.config == "I4"


def test_nissan_tb_i6():
    hint = infer_cylinder("TB48DE", 4.8, "NISSAN")
    assert hint.count == 6
    assert hint.config == "I6"
    assert hint.induction == "NATURALLY_ASPIRATED"


def test_honda_jseries_v6_if_disp_ok():
    hint = infer_cylinder("J30A", 3.0, "HONDA")
    assert hint.count == 6
    assert hint.config == "V6"


def test_dacia_renault_i3():
    hint = infer_cylinder("H4BT", 0.9, "DACIA")
    assert hint.count == 3
    assert hint.config == "I3"


def test_i3_induction_turbo():
    hint = infer_cylinder("B38", 1.2, "BMW")
    # B38 → first digit 3 → ≤4 → disp fallback (1.2L → I3)
    # but the [NBMS] pattern won't match "B38" (only 2 digits after B, not 3)
    # Actually B38 → m = re.match(r'^([NBMS])(\d)(\d)', "B38") → B, 3, 8 → matches!
    # tens = 3, ≤4 → disp=1.2 → I3
    assert hint.count == 3
    assert hint.config == "I3"
    assert hint.induction == "TURBOCHARGED"


def test_bmw_numeric_234ea_is_i4():
    hint = infer_cylinder("234EA", 2.3, "BMW")
    assert hint.count == 4
    assert hint.config == "I4"


def test_bmw_numeric_206s4_is_i6():
    hint = infer_cylinder("206S4", 2.0, "BMW")
    assert hint.count == 6
    assert hint.config == "I6"


def test_bmw_numeric_codes_match_tecdoc_extract():
    extract_path = Path(__file__).resolve().parents[2] / "tools" / "data" / "tecdoc_1q2019_engine_extract.csv"
    rows: list[tuple[str, float, int]] = []
    with extract_path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["brand"].strip().upper() != "BMW":
                continue
            code = row["engine_code"].strip()
            if not re.match(r"^\d\d\d", code):
                continue
            if not row["cylinder_count"].strip() or not row["displacement_cc"].strip():
                continue
            rows.append((code, float(row["displacement_cc"]) / 1000.0, int(row["cylinder_count"])))

    assert len(rows) == 54
    mismatches = [
        f"{code} (expected {expected}, got {got})"
        for code, disp_l, expected in rows
        if (got := infer_cylinder(code, disp_l, "BMW").count) != expected
    ]
    assert len(mismatches) == 0, f"Mismatched BMW numeric codes: {', '.join(mismatches)}"


def test_bmw_letter_prefixed_code_skips_numeric_rule():
    # T-AUD-214 correction 1: only three leading digits take the third-digit rule.
    hint = infer_cylinder("X24", 3.0, "BMW")
    assert hint.source == "disp_fallback"


# T-AUD-429: TecDoc 1Q2019 counts from labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-415.md
@pytest.mark.parametrize(
    ("code", "disp", "brand", "count", "config"),
    [
        ("M20B25", 2.5, "BMW", 6, "I6"),
        ("N20B20", 2.0, "BMW", 4, "I4"),
        ("M30B35", 3.4, "BMW", 6, "I6"),
        ("S38B38", 3.8, "BMW", 6, "I6"),
        ("M73B54", 5.4, "BMW", 12, "V12"),
        ("N74B60", 6.0, "BMW", 12, "V12"),
        ("S85B50", 5.0, "BMW", 10, "V10"),
        ("G4KC", 2.4, "HYUNDAI", 4, "I4"),
        ("G6BA", 2.7, "KIA", 6, "V6"),
        ("G8BA", 4.6, "HYUNDAI", 8, "V8"),
        ("G32B", 1.6, "HYUNDAI", 4, "I4"),
        ("J25A", 2.5, "HONDA", 6, "V6"),
        ("K8", 1.8, "MAZDA", 6, "V6"),
        ("KLZE", 2.5, "MAZDA", 6, "V6"),
        ("2JZGE", 3.0, "TOYOTA", 6, "I6"),
        ("B8444S", 4.4, "VOLVO", 8, "V8"),
        ("VK56DE", 5.6, "NISSAN", 8, "V8"),
        ("D4F", 1.2, "RENAULT", 4, "I4"),
        ("H5F", 1.2, "DACIA", 4, "I4"),
        ("UNKNOWN_CODE", 0.7, "UNKNOWN", 3, "I3"),
        ("AER", 1.0, "SEAT", 4, "I4"),
    ],
)
def test_t_aud_429_tecdoc_counts(code, disp, brand, count, config):
    hint = infer_cylinder(code, disp, brand)
    assert hint.count == count
    assert hint.config == config
