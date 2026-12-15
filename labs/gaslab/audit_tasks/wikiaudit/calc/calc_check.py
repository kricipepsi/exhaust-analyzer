"""Combustion plausibility check of the wiki and docs gas vectors (T-AUD-633).

A gas vector is the CO, CO2, O2, HC, NOx and lambda values that one register line (one ontology box) states for one
condition. Each value becomes an interval; checks C1-C4 compare it with `burn` / `brett` of CALC_T-AUD-624.py and
confirm on overlap. Writes calc_check.csv (`run`) or rebuilds it and compares the bytes (`check`).
"""

from __future__ import annotations

import csv
import glob
import importlib.util
import io
import itertools
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]  # labs/gaslab/audit_tasks/wikiaudit/calc -> repo root
CALC_PATH = HERE.parent / "local_ruling" / "CALC_T-AUD-624.py"
OUT_PATH = HERE / "calc_check.csv"

COLUMNS = ["vector_id", "register", "file", "line", "condition", "claim_ids", "co", "co2", "o2", "hc", "nox",
           "lambda", "computed_lambda", "c1", "c2", "c3", "c4", "verdict", "reason"]
VERDICTS = ("PASS", "FLAG", "NOT_CALCULABLE")
CHECKS = ("c1", "c2", "c3", "c4")

# R2: gas name patterns, the regexes of the task's P1 command (plus NOx, carried but not checked).
GAS_PATTERNS = [("lambda", r"lambda|λ"), ("co2", r"co2|co₂"), ("o2", r"(^|\W)o2|o₂"), ("co", r"(^|\W)co($|\W)"),
                ("hc", r"(^|\W)hc"), ("nox", r"nox")]
# Plan assumption 3: only a concentration unit makes a gas value (O2-sensor volts etc. are skipped).
GAS_UNITS = {"lambda": {"-", ""}, "co": {"% vol", "%"}, "co2": {"% vol", "%"}, "o2": {"% vol", "%"},
             "hc": {"ppm"}, "nox": {"ppm"}}
ONTOLOGY_FILE = "gas_lab_ontology.yaml"

# R3: tolerance of a bare / approximate value, and the span of an open `> x`.
APPROX_TOL = {"lambda": 0.02, "co": 0.1, "co2": 0.1, "o2": 0.1}
APPROX_REL = 0.10  # HC and NOx: 10 % of x
OPEN_SPAN = {"lambda": 0.5, "co": 1.0, "co2": 1.0, "o2": 1.0, "hc": 500.0, "nox": 500.0}

# R4 constants.
T_LAMBDA = 0.03  # analyser-vs-wideband spread up to 0.024 (Warguła 2026, T-AUD-518) plus HC uncertainty
CO_MISSING = (0.0, 0.1)  # C1: CO not stated
HC_MISSING = (0.0, 300.0)  # R3: HC not stated, ppm n-hexane
CO2_RAISE = 0.1  # correction C4: 4-gas analyser resolution, % vol
CARBON_CEILING = 16.0  # C2: petrol dry CO + CO2 max about 15.3-15.5 % vol, plus margin
NO_FREE_GAS = 0.3  # C3: % vol
LEAN_LO, RICH_HI = 1.02, 0.98  # C3 lambda thresholds
C4_LOW, C4_HIGH = 0.05, 1.5  # C4: catalyst lowers tailpipe CO; engines differ

_SPACES = "[ \u00a0\u2009\u202f]"  # thousands group: space, no-break, thin, narrow no-break
_NUM = rf"(\d+(?:{_SPACES}\d{{3}})*(?:\.\d+)?)"
_RX_RANGE = re.compile(rf"^[≈~]?\s*{_NUM}\s*[–-]\s*{_NUM}$")
_RX_APPROX = re.compile(rf"^([≈~]?)\s*{_NUM}$")
_RX_BOUND = re.compile(rf"^(<=|>=|<|≤|>|≥)\s*{_NUM}$")


def load_calc() -> ModuleType:
    """Import CALC_T-AUD-624.py by path (R1: no copy, no edit)."""
    spec = importlib.util.spec_from_file_location("calc_t_aud_624", CALC_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {CALC_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _num(text: str) -> float:
    return float(re.sub(_SPACES, "", text))


def gas_of(quantity: str, unit: str) -> str | None:
    """The one gas a quantity states, or None (no gas, several gases, or a non-concentration unit)."""
    q = quantity.lower()
    found = [gas for gas, pat in GAS_PATTERNS if re.search(pat, q)]
    if len(found) != 1:
        return None
    gas = found[0]
    return gas if unit.strip() in GAS_UNITS[gas] else None


def parse_value(text: str, gas: str) -> tuple[float, float]:
    """R3 interval of one value; raises ValueError on a form R3 does not name."""
    v = text.strip()
    if m := _RX_RANGE.match(v):
        a, b = _num(m.group(1)), _num(m.group(2))
        return (min(a, b), max(a, b))
    if m := _RX_BOUND.match(v):
        x = _num(m.group(2))
        if m.group(1) in ("<", "≤", "<="):
            return (0.0, x)
        return (x, x + max(x, OPEN_SPAN[gas]))
    if m := _RX_APPROX.match(v):
        x = _num(m.group(2))
        t = APPROX_TOL.get(gas, APPROX_REL * x)
        return (max(0.0, x - t), x + t)
    raise ValueError(f"unparsed value {text!r}")


def fmt(x: float) -> str:
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def fmt_iv(iv: tuple[float, float] | None) -> str:
    return "" if iv is None else f"{fmt(iv[0])}..{fmt(iv[1])}"


@dataclass
class Vector:
    register: str
    file: str
    line: int
    condition: str
    claim_ids: list[str] = field(default_factory=list)
    gases: dict[str, tuple[float, float]] = field(default_factory=dict)
    named: set[str] = field(default_factory=set)
    errors: list[str] = field(default_factory=list)
    vector_id: str = ""


def group(registers: dict[str, list[dict[str, str]]]) -> list[Vector]:
    """R2: group the gas claims of each register into vectors of 2 or more gases, in register then line order."""
    vectors: list[tuple[int, int, int, Vector]] = []
    for reg_idx, (register, rows) in enumerate(registers.items()):
        by_key: dict[tuple[str, ...], Vector] = {}
        order: dict[tuple[str, ...], int] = {}
        for row in rows:
            if row["class"] == "NON_DOMAIN":
                continue
            gas = gas_of(row["quantity"], row["unit"])
            if gas is None:
                continue
            file, cond = row["file"], row["condition"]
            key = (file, cond) if file.endswith(ONTOLOGY_FILE) else (file, row["line"], cond)
            line = int(row["line"])
            vec = by_key.get(key)
            if vec is None:
                vec = by_key[key] = Vector(register, file, line, cond)
                order[key] = len(order)
            vec.line = min(vec.line, line)
            vec.claim_ids.append(row["claim_id"])
            vec.named.add(gas)
            try:
                lo, hi = parse_value(row["value"], gas)
            except ValueError:
                vec.errors.append(f"{row['claim_id']} {gas} {row['value']!r}")
                continue
            if gas in vec.gases:  # plan assumption 4: two claims of one gas -> hull
                plo, phi = vec.gases[gas]
                lo, hi = min(lo, plo), max(hi, phi)
            vec.gases[gas] = (lo, hi)
        for key, vec in by_key.items():
            if len(vec.named) >= 2:  # correction C2: NOx counts
                vectors.append((reg_idx, vec.line, order[key], vec))
    vectors.sort(key=lambda t: t[:3])
    out = [t[3] for t in vectors]
    for i, vec in enumerate(out, 1):
        vec.vector_id = f"V{i:04d}"
    return out


def _overlap(a: tuple[float, float], b: tuple[float, float]) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]


def check(gases: dict[str, tuple[float, float]], calc: Any) -> dict[str, str]:
    """R4 checks C1-C4 and the verdict of one vector's intervals."""
    res = {c: "-" for c in CHECKS}
    res["computed_lambda"] = ""
    reasons: list[str] = []
    lam = gases.get("lambda")
    co, co2, o2 = gases.get("co"), gases.get("co2"), gases.get("o2")

    if co2 is not None and o2 is not None and lam is not None:  # C1
        co2_c = (max(co2[0], CO2_RAISE), max(co2[1], CO2_RAISE))
        if co2_c != co2:
            reasons.append(f"CO2 lo raised to {fmt(CO2_RAISE)} for C1")
        vals = [calc.brett(b, a, o, h) for a, b, o, h in
                itertools.product(co or CO_MISSING, co2_c, o2, gases.get("hc", HC_MISSING))]
        comp = (min(vals), max(vals))
        res["computed_lambda"] = fmt_iv(comp)
        if _overlap(comp, (lam[0] - T_LAMBDA, lam[1] + T_LAMBDA)):
            res["c1"] = "PASS"
        else:
            res["c1"] = "FLAG"
            reasons.append(f"C1: computed {fmt_iv(comp)} vs stated {fmt_iv(lam)} (±{fmt(T_LAMBDA)})")

    if co is not None and co2 is not None:  # C2
        low_sum = co[0] + co2[0]
        if low_sum > CARBON_CEILING:
            res["c2"] = "FLAG"
            reasons.append(f"C2: CO+CO2 lo {fmt(low_sum)} > {fmt(CARBON_CEILING)} % vol")
        else:
            res["c2"] = "PASS"

    if lam is not None:  # C3
        if lam[0] > LEAN_LO and o2 is not None:
            res["c3"] = "FLAG" if o2[1] < NO_FREE_GAS else "PASS"
            if res["c3"] == "FLAG":
                reasons.append(f"C3: lean lambda {fmt_iv(lam)} with O2 hi {fmt(o2[1])} < {fmt(NO_FREE_GAS)}")
        elif lam[1] < RICH_HI and co is not None:
            res["c3"] = "FLAG" if co[1] < NO_FREE_GAS else "PASS"
            if res["c3"] == "FLAG":
                reasons.append(f"C3: rich lambda {fmt_iv(lam)} with CO hi {fmt(co[1])} < {fmt(NO_FREE_GAS)}")

    if lam is not None and lam[1] < 1.0 and co is not None:  # C4
        burn_co = [calc.burn(x)["CO"] for x in lam]
        band = (C4_LOW * min(burn_co), C4_HIGH * max(burn_co))
        if _overlap(co, band):
            res["c4"] = "PASS"
        else:
            res["c4"] = "FLAG"
            reasons.append(f"C4: CO {fmt_iv(co)} vs burn band {fmt_iv(band)} at lambda {fmt_iv(lam)}")

    ran = [res[c] for c in CHECKS if res[c] != "-"]
    if "FLAG" in ran:
        res["verdict"] = "FLAG"
    elif ran:
        res["verdict"] = "PASS"
    else:
        res["verdict"] = "NOT_CALCULABLE"
        reasons.append("no check applies")
    res["reason"] = "; ".join(reasons)
    return res


def build(registers: dict[str, list[dict[str, str]]], calc: Any) -> list[dict[str, str]]:
    """R5 report rows, sorted by vector_id."""
    report = []
    for vec in group(registers):
        if vec.errors:
            res = {c: "-" for c in CHECKS}
            res.update(computed_lambda="", verdict="NOT_CALCULABLE", reason="unparsed: " + "; ".join(vec.errors))
        else:
            res = check(vec.gases, calc)
        row = {"vector_id": vec.vector_id, "register": vec.register, "file": vec.file, "line": str(vec.line),
               "condition": vec.condition, "claim_ids": " ".join(vec.claim_ids)}
        row.update({g: fmt_iv(vec.gases.get(g)) for g in ("co", "co2", "o2", "hc", "nox", "lambda")})
        row.update(res)
        report.append(row)
    return report


def render(report: list[dict[str, str]]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(report)
    return buf.getvalue()


def summary(report: list[dict[str, str]]) -> str:
    """Counts for the last line: verdicts, then per check PASS/FLAG/- (correction C5)."""
    parts = [f"vectors {len(report)}"] + [f"{v} {sum(r['verdict'] == v for r in report)}" for v in VERDICTS]
    for c in CHECKS:
        parts.append(f"{c.upper()} " + "/".join(str(sum(r[c] == s for r in report)) for s in ("PASS", "FLAG", "-")))
    parts.append(f"C1_CO2_RAISED {sum('CO2 lo raised' in r['reason'] for r in report)}")
    return " ".join(parts)


def read_registers() -> dict[str, list[dict[str, str]]]:
    if not ((ROOT / "labs").is_dir() and (ROOT / "apps").is_dir()):
        raise SystemExit(f"CALC FAIL repo root not found at {ROOT}")
    paths = [ROOT / "labs/gaslab/audit_tasks/wikiaudit/claims.csv"]
    paths += [Path(p) for p in sorted(glob.glob(str(ROOT / "apps/wired/audit_tasks/labaudit/*_claims.csv")))]
    registers = {}
    for p in paths:
        with p.open(encoding="utf-8", newline="") as fh:
            registers[p.relative_to(ROOT).as_posix()] = list(csv.DictReader(fh))
    return registers


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    if len(argv) != 1 or argv[0] not in ("run", "check"):
        print("usage: calc_check.py run|check", file=sys.stderr)
        return 2
    report = build(read_registers(), load_calc())
    text = render(report)
    if argv[0] == "run":
        OUT_PATH.write_bytes(text.encode("utf-8"))
        print(f"CALC OK {summary(report)}")
        return 0
    if not OUT_PATH.exists():
        print(f"CALC FAIL {OUT_PATH.name} missing; {summary(report)}")
        return 1
    on_disk = OUT_PATH.read_bytes().decode("utf-8")  # correction C8: compare bytes, not parsed rows
    if on_disk != text:
        built, disk = text.split("\n"), on_disk.split("\n")
        first = next((i for i, (a, b) in enumerate(zip(built, disk, strict=False)) if a != b), min(len(built), len(disk)))
        print(f"CALC FAIL {OUT_PATH.name} differs from rebuild at line {first + 1}; {summary(report)}")
        return 1
    print(f"CALC OK {summary(report)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
