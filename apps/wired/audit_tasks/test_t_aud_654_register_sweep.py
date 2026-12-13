"""T-AUD-654: standing sweep of the wiki/docs claim registers and the fact register.

No gate ran the register checks, so the comlab docs register failed from T-AUD-640 to T-AUD-653 unseen (T-AUD-651
ruling). This test runs, for every (lab, set) in labaudit/register.py PREFIX, `check` and `coverage`; for the GASLab
wiki register, `extract_candidates.py coverage` and `check_claims.py --scope all`; and `facts.py check` with no OPEN
or CONTRADICTED fact. T-AUD-659: for each code register group, `check_code_claims.py` and
`extract_code_candidates.py --coverage`. The tools run as subprocesses with `-I -B`, as Cowork runs them; check and
coverage write nothing. T-AUD-681: `crosscheck.py check` for the 5 crosscheck sheets.
"""
from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
LABAUDIT = HERE / "labaudit"
WIKIAUDIT = REPO / "labs/gaslab/audit_tasks/wikiaudit"
REGISTER = LABAUDIT / "register.py"
CODEAUDIT = HERE / "codeaudit"
CODE_GROUPS = ("comlab", "gaslab", "rest", "vinlab")  # extract_code_candidates.py GROUPS at T-AUD-659
WIKI_REGISTERS = [WIKIAUDIT / "claims.csv", *(LABAUDIT / f"{lab}_wiki_claims.csv" for lab in
                  ("comlab", "dtclab", "obdlab", "dnalab", "symptomlab", "vinlab"))]
CLOSING = Path("C:/4DApp/external_research/wiki_claims_closing.csv")
# sheet -> (code claims file, prefix); dtclab and obdlab are slices of claims_rest.csv (T-AUD-33)
SHEETS = {"comlab": ("claims_comlab.csv", ""), "gaslab": ("claims_gaslab.csv", ""),
          "dtclab": ("claims_rest.csv", "labs/dtclab/"), "obdlab": ("claims_rest.csv", "labs/obdlab/"),
          "vinlab": ("claims_vinlab.csv", ""), "wired": ("claims_rest.csv", "apps/wired/"),
          "ui": ("claims_rest.csv", "apps/ui/")}


def _load_register():
    spec = importlib.util.spec_from_file_location("t_aud_654_register", REGISTER)
    mod = importlib.util.module_from_spec(spec)
    old, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # no __pycache__ in the clone
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = old
    return mod


SETS = sorted(_load_register().PREFIX)
# The 14 sets at T-AUD-654; a new set joins the sweep through PREFIX, a lost one fails here.
BASELINE = {(lab, kind) for lab in ("comlab", "dtclab", "obdlab", "dnalab", "symptomlab", "vinlab") for kind in ("wiki", "docs")}
BASELINE |= {("gaslab", "docs"), ("repo", "docs")}


def _run(script: Path, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, "-I", "-B", str(script), *args], capture_output=True, text=True,
                          encoding="utf-8", env=env, timeout=300)


def _last(proc: subprocess.CompletedProcess) -> str:
    lines = proc.stdout.strip().splitlines()
    return lines[-1] if lines else ""


def test_sweep_covers_every_register_set():
    assert BASELINE <= set(SETS), sorted(BASELINE - set(SETS))


@pytest.mark.parametrize(("lab", "kind"), SETS, ids=[f"{lab}-{kind}" for lab, kind in SETS])
def test_lab_register_check(lab: str, kind: str):
    proc = _run(REGISTER, "check", "--lab", lab, "--set", kind)
    assert proc.returncode == 0 and _last(proc).startswith("CLAIMS OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


@pytest.mark.parametrize(("lab", "kind"), SETS, ids=[f"{lab}-{kind}" for lab, kind in SETS])
def test_lab_register_coverage(lab: str, kind: str):
    proc = _run(REGISTER, "coverage", "--lab", lab, "--set", kind)
    assert proc.returncode == 0 and _last(proc).startswith("COVERAGE OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


@pytest.mark.parametrize("group", CODE_GROUPS)
def test_code_register_check(group: str):
    proc = _run(CODEAUDIT / "check_code_claims.py", "--group", group)
    assert proc.returncode == 0 and _last(proc).startswith("CLAIMS OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


@pytest.mark.parametrize("group", CODE_GROUPS)
def test_code_register_coverage(group: str):
    proc = _run(CODEAUDIT / "extract_code_candidates.py", "--group", group, "--coverage")
    assert proc.returncode == 0 and _last(proc).startswith("COVERAGE OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


def _crosscheck(sheet: Path, code: str, prefix: str) -> subprocess.CompletedProcess:
    args = ["check", "--code", str(CODEAUDIT / code), "--wiki", *map(str, WIKI_REGISTERS), "--closing", str(CLOSING),
            "--sheet", str(sheet)]
    return _run(CODEAUDIT / "crosscheck.py", *args, *(["--prefix", prefix] if prefix else []))


@pytest.mark.parametrize("lab", sorted(SHEETS))
def test_crosscheck_sheet(lab: str):
    proc = _crosscheck(CODEAUDIT / f"crosscheck_{lab}.csv", *SHEETS[lab])
    assert proc.returncode == 0 and _last(proc).startswith("CROSSCHECK OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


def test_crosscheck_goes_red_on_a_missing_row(tmp_path: Path):
    """A domain code claim with no sheet row fails the check (copy in tmp_path). Line drift is check_code_claims' job."""
    lines = (CODEAUDIT / "crosscheck_gaslab.csv").read_text(encoding="utf-8").splitlines(keepends=True)
    dropped = lines[1].split(",")[0]
    sheet = tmp_path / "crosscheck_gaslab.csv"
    sheet.write_text(lines[0] + "".join(lines[2:]), encoding="utf-8")
    proc = _crosscheck(sheet, *SHEETS["gaslab"])
    assert proc.returncode == 1 and "ERROR" in proc.stdout and dropped in proc.stdout, proc.stdout[-2000:]


def test_gaslab_wiki_register_coverage():
    proc = _run(WIKIAUDIT / "extract_candidates.py", "coverage")
    assert proc.returncode == 0 and _last(proc).startswith("COVERAGE OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


def test_gaslab_wiki_register_claims():
    proc = _run(WIKIAUDIT / "check_claims.py", "--scope", "all")
    assert proc.returncode == 0 and _last(proc).startswith("CLAIMS OK"), proc.stdout[-2000:] + proc.stderr[-2000:]


def test_facts_check_no_open_or_contradicted():
    proc = _run(WIKIAUDIT / "facts/facts.py", "check")
    last = _last(proc)
    assert proc.returncode == 0 and last.startswith("OK facts"), proc.stdout[-2000:] + proc.stderr[-2000:]
    status = {k: int(v) for k, v in re.findall(r"\b([A-Z_]+) (\d+)", last.split("status", 1)[1])}
    assert status and status.get("OPEN", 0) == 0 and status.get("CONTRADICTED", 0) == 0, last


def test_coverage_goes_red_on_an_unregistered_wiki_line(tmp_path: Path):
    """The demo the ledger asks for, in a temp copy: a digit-bearing domain line appended to a wiki fails coverage."""
    lab = "obdlab"
    mirror = tmp_path / "apps/wired/audit_tasks/labaudit"
    mirror.mkdir(parents=True)
    shutil.copy2(REGISTER, mirror / "register.py")
    shutil.copy2(LABAUDIT / f"{lab}_wiki_candidates.csv", mirror / f"{lab}_wiki_candidates.csv")
    shutil.copytree(REPO / "labs" / lab / "wiki", tmp_path / "labs" / lab / "wiki")
    script = mirror / "register.py"

    green = _run(script, "coverage", "--lab", lab, "--set", "wiki")
    assert green.returncode == 0 and _last(green).startswith("COVERAGE OK"), green.stdout[-2000:] + green.stderr

    page = sorted((tmp_path / "labs" / lab / "wiki").rglob("*.md"))[0]
    with page.open("a", encoding="utf-8", newline="\n") as f:
        f.write("\nWarm idle CO stays below 0.3 % vol on a healthy catalyst car.\n")
    red = _run(script, "coverage", "--lab", lab, "--set", "wiki")
    assert red.returncode == 1, red.stdout[-2000:] + red.stderr
    assert "MISSING" in red.stdout and "0.3 % vol" in red.stdout, red.stdout[-2000:]
