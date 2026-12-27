"""Calculation check for test-CSV cases (T-AUD-937).

Reads a v6 or v7 test CSV and prints, per case, PASS, FAIL or ABSENT for nine fixed checks, with the formula and
the values. It gives no engine verdict and changes no case. The slice rows T-AUD-938..955 run it.

Usage: check_case.py <csv_path> [--case <case_id>]
Exit: 0 every row printed; 1 a row raised (printed as ``<case_id> | ERROR (<text>)``); 2 ``--case`` not found.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import obdlab
from comlab.core.lab_pipeline_aggregator import _DEFAULT_LAMBDA_TOLERANCE
from gaslab.brettschneider import lambda_chem
from gaslab.contracts import GasLabPayload, GasReading, SampleValidity
from gaslab.validity_gates import dilution_gate, sample_validity
from obdlab.core.o2_normalizer import _PID_MAX_VOLTAGE, _PID_MIN_VOLTAGE
from obdlab.schemas.payload import OBDLivePayload
from pydantic import BaseModel

Check = tuple[str, str, str]

CHECK_NAMES = (
    "G_RANGE",
    "G_RANGE_2500",
    "G_VALIDITY",
    "G_LAMBDA",
    "G_LAMBDA_2500",
    "O_RANGE",
    "O_REQUIRED",
    "C_CRANK",
    "C_NOFAULT",
)

GAS_IDLE = ("hc", "co", "co2", "o2", "nox")
GAS_2500 = tuple(f"{c}_2500" for c in GAS_IDLE)


def _field_bounds(model: type[BaseModel], field: str) -> tuple[float, float]:
    """The ``ge``/``le`` bounds a lab holds as Pydantic field metadata."""
    meta = model.model_fields[field].metadata
    lo = next(getattr(m, "ge") for m in meta if hasattr(m, "ge"))
    hi = next(getattr(m, "le") for m in meta if hasattr(m, "le"))
    return float(lo), float(hi)


def _sensor_bounds(field: str) -> tuple[float, float]:
    """The ``min``/``max`` bounds OBDLab holds for an input in its sensor-bounds JSON."""
    path = Path(obdlab.__file__).parent / "config" / "physical_sensor_bounds.json"
    bounds = json.loads(path.read_text(encoding="utf-8"))["bounds"][field]
    return float(bounds["min"]), float(bounds["max"])


LAMBDA_MEASURED_RANGE = _field_bounds(GasLabPayload, "lambda_measured")

# CSV column -> OBDLab range (OBDLivePayload field metadata; MAP: sensor-bounds JSON; O2 volts: SAE J1979 PID range in o2_normalizer).
OBD_RANGES: dict[str, tuple[float, float]] = {
    "rpm": _field_bounds(OBDLivePayload, "engine_rpm"),
    "ect": _field_bounds(OBDLivePayload, "coolant_temp_c"),
    "stft_b1": _field_bounds(OBDLivePayload, "shrtft1"),
    "ltft_b1": _field_bounds(OBDLivePayload, "longft1"),
    "stft_b2": _field_bounds(OBDLivePayload, "shrtft2"),
    "ltft_b2": _field_bounds(OBDLivePayload, "longft2"),
    "maf": _field_bounds(OBDLivePayload, "mass_airflow_gps"),
    "map": _sensor_bounds("manifold_vacuum_kpa"),
    "obd_lambda": _field_bounds(OBDLivePayload, "normalized_obd_lambda"),
    "o2_downstream_voltage": (_PID_MIN_VOLTAGE, _PID_MAX_VOLTAGE),
    "o2_upstream_voltage": (_PID_MIN_VOLTAGE, _PID_MAX_VOLTAGE),  # v7 column
}
UPSTREAM_SKIP_TYPE = "WIDEBAND_LINEAR"  # T-AUD-933: OBDLab reads no volts for this sensor type

OBD_TRIGGER = ("rpm", "ect", "maf", "map", "stft_b1", "ltft_b1", "stft_b2", "ltft_b2", "obd_lambda")
OBD_REQUIRED = ("rpm", "ect", "stft_b1", "ltft_b1")  # T-AUD-845
CRANK_SYMPTOMS = ("non_starter", "lean_no_start")
# validity_gates.py dilution_gate: `return carbon_sum > 6.0  # wiki: GAS_WIKI §6.2` (the decision calls dilution_gate)
DILUTION_FLOOR_TEXT = "6.0"
NOFAULT_SOURCES = ("G_VALIDITY", "G_LAMBDA", "O_RANGE", "O_REQUIRED")

ALL_COLUMNS = (
    *GAS_IDLE,
    "lambda_analyser",
    *GAS_2500,
    "lambda_2500",
    *OBD_RANGES,
    "upstream_o2_type",
    "primary_symptom",
    "expected_top_fault_family",
)


def _cell(row: dict[str, str], col: str) -> str:
    """A cell, stripped; a column missing from the file (a v7 column in v6) is blank."""
    return (row.get(col) or "").strip()


def _n(x: float) -> str:
    return f"{round(x, 6):g}"


def _gas_range(row: dict[str, str], cols: tuple[str, ...], lam_col: str) -> tuple[Check, GasReading | None]:
    name = "G_RANGE" if lam_col == "lambda_analyser" else "G_RANGE_2500"
    cells = [_cell(row, c) for c in cols]
    lam = _cell(row, lam_col)
    lam_text = f"{lam_col}={lam}" if lam else f"{lam_col} blank"
    blank = [c for c, v in zip(cols, cells, strict=True) if not v]
    if blank:
        return (name, "ABSENT", f"blank: {', '.join(blank)}; {lam_text}"), None
    values = ", ".join(f"{c}={v}" for c, v in zip(cols, cells, strict=True))
    try:
        hc, co, co2, o2, nox = (float(v) for v in cells)
        reading = GasReading(hc=int(round(hc)), co=co, co2=co2, o2=o2, nox=int(round(nox)))
    except (ValueError, OverflowError) as exc:
        return (name, "FAIL", f"{exc}; {values}; {lam_text}"), None
    if lam:
        lo, hi = LAMBDA_MEASURED_RANGE
        try:
            lam_ok = lo <= float(lam) <= hi
        except ValueError:
            lam_ok = False
        if not lam_ok:
            return (name, "FAIL", f"{values}; {lam_col}={lam} outside {lo:g}-{hi:g}"), None
    return (name, "PASS", f"{values}; {lam_text}"), reading


def _validity(reading: GasReading | None, range_status: str) -> Check:
    if reading is None:
        return ("G_VALIDITY", "ABSENT", f"G_RANGE {range_status}")
    verdict = sample_validity(reading)
    status = "FAIL" if verdict == SampleValidity.INVALID else "PASS"
    co, co2, o2 = reading.co, reading.co2, reading.o2
    detail = f"{verdict.value}; co+co2+o2={_n(co)}+{_n(co2)}+{_n(o2)}={_n(co + co2 + o2)}; co+co2={_n(co + co2)}"
    return ("G_VALIDITY", status, detail)


def _lambda(row: dict[str, str], reading: GasReading | None, range_status: str, lam_col: str) -> Check:
    name = "G_LAMBDA" if lam_col == "lambda_analyser" else "G_LAMBDA_2500"
    lam = _cell(row, lam_col)
    if not lam:
        return (name, "ABSENT", f"{lam_col} blank")
    range_name = "G_RANGE" if lam_col == "lambda_analyser" else "G_RANGE_2500"
    if reading is None:
        return (name, "ABSENT", f"{range_name} {range_status}")
    measured = float(lam)
    chem = lambda_chem(reading)
    diff = abs(chem - measured)
    status = "PASS" if diff <= _DEFAULT_LAMBDA_TOLERANCE else "FAIL"
    detail = (
        f"lambda_chem={chem:.3f}; {lam_col}={measured:.3f}; diff={diff:.3f}; tol={_DEFAULT_LAMBDA_TOLERANCE:g}"
    )
    return (name, status, detail)


def _obd_range(row: dict[str, str]) -> Check:
    checked: list[str] = []
    fails: list[str] = []
    skipped = ""
    for col, (lo, hi) in OBD_RANGES.items():
        value = _cell(row, col)
        if not value:
            continue
        if col == "o2_upstream_voltage" and _cell(row, "upstream_o2_type") == UPSTREAM_SKIP_TYPE:
            skipped = f"{col}={value} not checked ({UPSTREAM_SKIP_TYPE})"
            continue
        try:
            x = float(value)
        except ValueError:
            fails.append(f"{col}={value!r} not a number")
            continue
        if lo <= x <= hi:
            checked.append(f"{col}={value}")
        else:
            fails.append(f"{col}={value} outside {lo:g}-{hi:g}")
    if fails:
        return ("O_RANGE", "FAIL", "; ".join(fails))
    if not checked:
        return ("O_RANGE", "ABSENT", skipped or "no OBD column")
    return ("O_RANGE", "PASS", "; ".join([", ".join(checked), *([skipped] if skipped else [])]))


def _obd_required(row: dict[str, str]) -> Check:
    if not any(_cell(row, c) for c in OBD_TRIGGER):
        return ("O_REQUIRED", "ABSENT", "no OBD column")
    missing = [c for c in OBD_REQUIRED if not _cell(row, c)]
    if missing:
        return ("O_REQUIRED", "FAIL", f"missing: {', '.join(missing)}")
    return ("O_REQUIRED", "PASS", f"present: {', '.join(OBD_REQUIRED)}")


def _crank(row: dict[str, str], reading: GasReading | None, range_status: str) -> Check:
    symptom = _cell(row, "primary_symptom")
    if symptom not in CRANK_SYMPTOMS:
        return ("C_CRANK", "ABSENT", f"primary_symptom={symptom or 'blank'}")
    if reading is None:
        return ("C_CRANK", "ABSENT", f"{symptom}; G_RANGE {range_status}")
    running = dilution_gate(reading)
    carbon = f"co+co2={_n(reading.co)}+{_n(reading.co2)}={_n(reading.co + reading.co2)}"
    detail = f"{symptom}; {carbon} {'>' if running else '<='} {DILUTION_FLOOR_TEXT}"
    return ("C_CRANK", "FAIL" if running else "PASS", detail)


def _nofault(row: dict[str, str], results: list[Check]) -> Check:
    family = _cell(row, "expected_top_fault_family")
    if family != "no_fault":
        return ("C_NOFAULT", "ABSENT", f"family={family or 'blank'}")
    failing = [n for n, s, _ in results if n in NOFAULT_SOURCES and s == "FAIL"]
    if failing:
        return ("C_NOFAULT", "FAIL", f"no_fault; FAIL in {', '.join(failing)}")
    return ("C_NOFAULT", "PASS", f"no_fault; no FAIL in {', '.join(NOFAULT_SOURCES)}")


def check_row(row: dict[str, str]) -> list[Check]:
    """The nine checks of one CSV row, in R2 order, as (name, status, detail)."""
    g_range, idle = _gas_range(row, GAS_IDLE, "lambda_analyser")
    g_range_2500, high = _gas_range(row, GAS_2500, "lambda_2500")
    results = [
        g_range,
        g_range_2500,
        _validity(idle, g_range[1]),
        _lambda(row, idle, g_range[1], "lambda_analyser"),
        _lambda(row, high, g_range_2500[1], "lambda_2500"),
        _obd_range(row),
        _obd_required(row),
        _crank(row, idle, g_range[1]),
    ]
    results.append(_nofault(row, results))
    return results


def format_line(case_id: str, checks: list[Check]) -> str:
    """One output line: the case_id, then ``NAME=STATUS (detail)`` per check, joined by `` | ``."""
    fields = [f"{n}={s}" + (f" ({d})" if d else "") for n, s, d in checks]
    return " | ".join([case_id, *fields])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Calculation check for v6/v7 test-CSV cases (T-AUD-937).")
    parser.add_argument("csv_path")
    parser.add_argument("--case", dest="case_id")
    args = parser.parse_args(argv)

    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if args.case_id is not None:
        rows = [r for r in rows if _cell(r, "case_id") == args.case_id]
        if not rows:
            print(f"case {args.case_id} not found in {args.csv_path}", file=sys.stderr)
            return 2

    errored = False
    for row in rows:
        case_id = _cell(row, "case_id")
        try:
            line = format_line(case_id, check_row(row))
        except Exception as exc:  # noqa: BLE001 — R3: an unexpected row error prints and the run exits 1
            line = f"{case_id} | ERROR ({exc})"
            errored = True
        print(line)
    return 1 if errored else 0


if __name__ == "__main__":
    sys.exit(main())
