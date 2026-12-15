"""T-AUD-936: print the SPEC.md section (d) per-case ruling table for the v7 test CSV.

Reads the v6 master CSV given as the only argument and prints one Markdown table line per
``case_id``: the rulings of SPEC.md section (c) whose column trigger matches the case, and the
v6 columns those rulings may change. A trigger marks a case for the T-AUD-937 re-check; it is
not a new expected value (SPEC.md section (b)). Standard library only; run with ``python -I``.

Usage: python -I gen_case_table.py D:/4DLab/TestSuite/cases_petrol_master_v6.csv
"""

from __future__ import annotations

import csv
import re
import sys
from collections.abc import Callable
from pathlib import Path

Row = dict[str, str]

STATE = "expected_state"
TOP = "expected_top_fault"
FAMILY = "expected_top_fault_family"
CMIN = "expected_confidence_min"
CMAX = "expected_confidence_max"
QUALITY = "expected_input_quality"

# GASLab GasReading bounds (labs/gaslab/gaslab/contracts.py, vocab: GAS_VOCABULARY §2), read by T-AUD-852.
GAS_BOUNDS = {"hc": (0.0, 20_000.0), "co": (0.0, 15.0), "co2": (0.0, 22.0), "o2": (0.0, 22.0), "nox": (0.0, 5_000.0)}
# GasLabPayload.lambda_measured bounds (contracts.py, wiki: 04_inter_gas_grammar_validity_gates.md §4.15).
LAMBDA_MEASURED_BOUNDS = (0.5, 2.0)
# OBDLab o2_normalizer _LAMBDA_MIN/_LAMBDA_MAX (wiki: §5), checked by wired since T-AUD-692 R1b.
WIDEBAND_LAMBDA_BOUNDS = (0.7, 1.3)
# Narrowband J1979 volts range OBDLab rejects since T-AUD-812; wired aborts on it since T-AUD-931.
NARROWBAND_VOLTS_BOUNDS = (0.0, 1.275)
# Freeze-frame warm threshold moved from 70.0 to 75.0 by T-AUD-799.
FF_WARM_OLD, FF_WARM_NEW = 70.0, 75.0
# OBD_VOCABULARY §23.1 CRITICAL_OVERHEAT, the NF-001 exclusion of T-AUD-923.
CRITICAL_OVERHEAT_ECT = 120.0
# T-AUD-804 collision override: co + co2 < 15.0; leak branch HC <= 100; rich branch lambda < 1 and CO > 1.0.
COLLISION_CO_CO2_SUM = 15.0
COLLISION_LEAK_MAX_HC = 100.0
COLLISION_RICH_MIN_CO = 1.0

GAS_2500 = ("hc_2500", "co_2500", "co2_2500", "o2_2500", "nox_2500", "lambda_2500")
OBD_LIVE = ("rpm", "maf", "map", "stft_b1", "ltft_b1", "stft_b2", "ltft_b2")
# T-AUD-845: the OBDLab translator rejects a frame without engine_rpm, coolant_temp_c, shrtft1 or longft1.
OBD_REQUIRED = ("rpm", "ect", "stft_b1", "ltft_b1")


def num(row: Row, col: str) -> float | None:
    """Return the cell as a float, or None when it is blank or not a number."""
    text = row.get(col, "").strip()
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def blank(row: Row, col: str) -> bool:
    return not row.get(col, "").strip()


def outside(value: float | None, bounds: tuple[float, float]) -> bool:
    return value is not None and not (bounds[0] <= value <= bounds[1])


def top_matches(row: Row, pattern: str) -> bool:
    return re.search(pattern, row.get(TOP, ""), re.IGNORECASE) is not None


def is_sentinel(row: Row) -> bool:
    return row.get(STATE, "") == "invalid_input" or row.get(TOP, "").upper().startswith(("INVALID", "FAIL_", "WARN_"))


def gas_out_of_range(row: Row) -> bool:
    for gas, bounds in GAS_BOUNDS.items():
        for col in (gas, f"{gas}_2500"):
            if outside(num(row, col), bounds):
                return True
    return outside(num(row, "lambda_analyser"), LAMBDA_MEASURED_BOUNDS)


def obd_out_of_range(row: Row) -> bool:
    return outside(num(row, "obd_lambda"), WIDEBAND_LAMBDA_BOUNDS) or outside(
        num(row, "o2_downstream_voltage"), NARROWBAND_VOLTS_BOUNDS
    )


def ff_warm_band(row: Row) -> bool:
    ff_ect = num(row, "ff_ect")
    return ff_ect is not None and FF_WARM_OLD <= ff_ect < FF_WARM_NEW


def co_co2_collision(row: Row) -> bool:
    """CO + CO2 below the split, with the leak branch (HC <= 100) or the rich branch (lambda < 1, CO > 1.0)."""
    co, co2, hc, lam = num(row, "co"), num(row, "co2"), num(row, "hc"), num(row, "lambda_analyser")
    if co is None or co2 is None or co + co2 >= COLLISION_CO_CO2_SUM:
        return False
    return (hc is not None and hc <= COLLISION_LEAK_MAX_HC) or (lam is not None and lam < 1.0 and co > COLLISION_RICH_MIN_CO)


def zero_carbon(row: Row) -> bool:
    return num(row, "co") == 0.0 and num(row, "co2") == 0.0


def overheat(row: Row) -> bool:
    ect = num(row, "ect")
    return (ect is not None and ect >= CRITICAL_OVERHEAT_ECT) or row.get("primary_symptom", "") == "overheating"


def misfire_dtc(row: Row) -> bool:
    return re.search(r"P03(0\d|1[0-2])", row.get("dtcs", "") + "," + row.get("ff_dtcs", "")) is not None


def cranking_or_cold(row: Row) -> bool:
    return (
        row.get("primary_symptom", "") in ("non_starter", "lean_no_start")
        or row.get(FAMILY, "") == "non_starter"
        or row.get("engine_temp", "") == "cold"
        or row.get(TOP, "").startswith("ns_")
    )


# (ruling id, trigger, v6 columns that may change). The order is the SPEC.md section (c) order.
RULES: list[tuple[str, Callable[[Row], bool], tuple[str, ...]]] = [
    ("831", cranking_or_cold, (TOP, FAMILY, STATE, CMIN, CMAX)),
    ("833", lambda r: r.get(FAMILY, "") == "cam_timing"
     or top_matches(r, r"cam|timing|vvt|piston_ring|rings|oil_burn|dead_catalyst|overwhelm"), (STATE, CMIN, CMAX)),
    ("840", lambda r: any(not blank(r, c) for c in OBD_LIVE), (CMIN, CMAX)),
    ("846", lambda r: not blank(r, "maf") and (num(r, "rpm") or 0.0) <= 0.0, (CMIN, CMAX)),
    ("841", lambda r: blank(r, "ect"), (TOP, FAMILY, STATE, CMIN, CMAX)),
    ("845", lambda r: any(not blank(r, c) for c in OBD_LIVE)
     and any(blank(r, c) for c in OBD_REQUIRED), (TOP, FAMILY, STATE, QUALITY, CMIN, CMAX)),
    ("852", gas_out_of_range, (TOP, FAMILY, STATE, QUALITY, CMIN, CMAX)),
    ("931", obd_out_of_range, (TOP, FAMILY, STATE, QUALITY, CMIN, CMAX)),
    ("932", lambda r: blank(r, "lambda_analyser"), (STATE, QUALITY)),
    ("835", lambda r: top_matches(
        r, r"light_?off|retard|late_ignition|overwhelm|dead_catalyst|intake_valve_carbon|gdi_carbon|gdi_intake"
        r"|head_gasket|coolant|egr|advance|spark_plug|coil|ignition|incomplete"), (TOP, CMAX)),
    ("788", lambda r: r.get("primary_symptom", "") not in ("", "none"), (TOP, FAMILY, STATE, CMIN, CMAX)),
    ("789", lambda r: r.get(FAMILY, "") == "no_fault", (STATE, CMIN, CMAX)),
    ("797", is_sentinel, (TOP, STATE)),
    ("799", ff_warm_band, (TOP, STATE)),
    ("801", lambda r: not blank(r, "ect") and not blank(r, "ff_ect"), (STATE,)),
    ("803", lambda r: top_matches(r, r"vvt"), (TOP,)),
    ("804", co_co2_collision, (TOP, FAMILY)),
    ("806", zero_carbon, (TOP, FAMILY)),
    ("807", lambda r: any(not blank(r, c) for c in GAS_2500), (TOP, STATE)),
    ("809", lambda r: r.get(FAMILY, "") == "catalyst_failure", (TOP,)),
    ("811", lambda r: blank(r, "fuel_status"), (STATE, CMIN, CMAX)),
    ("815", lambda r: r.get(FAMILY, "") == "no_fault" and not blank(r, "dtcs"), (TOP, STATE)),
    ("822", misfire_dtc, (TOP, CMAX)),
    ("921", lambda r: r.get(FAMILY, "") == "lean_condition" or top_matches(r, r"lean_misfire"), (TOP,)),
    ("923", overheat, (TOP, STATE)),
]


def table_lines(rows: list[Row], fieldnames: list[str]) -> list[str]:
    """Return the Markdown table: header, separator and one line per case."""
    lines = ["| case_id | rulings (T-AUD-) | v6 columns that may change |", "| --- | --- | --- |"]
    for row in rows:
        hits = [(rid, cols) for rid, trigger, cols in RULES if trigger(row)]
        changed = {col for _, cols in hits for col in cols}
        rulings = ", ".join(rid for rid, _ in hits) or "none"
        columns = ", ".join(f"`{c}`" for c in fieldnames if c in changed) or "none"
        lines.append(f"| {row['case_id']} | {rulings} | {columns} |")
    return lines


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print((__doc__ or "").strip().splitlines()[-1], file=sys.stderr)
        return 2
    with Path(argv[1]).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fieldnames = list(reader.fieldnames or [])
    if "case_id" not in fieldnames:
        print(f"no case_id column in {argv[1]}", file=sys.stderr)
        return 1
    print("\n".join(table_lines(rows, fieldnames)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
