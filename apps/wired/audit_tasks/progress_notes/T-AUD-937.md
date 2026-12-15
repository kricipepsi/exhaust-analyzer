# T-AUD-937 progress note: check_case.py

Task: `repo/apps/wired/audit_tasks/T-AUD-937_check_case_calc_937(3).md` (plan: NONE).

## Baseline

- `git status --porcelain`: no line. Branch `audit-T-AUD-fixes-20261211`. BASE `8ea0ff80`.
- Preconditions: `checked`, no `MISSING`, no `EXISTS`.
- P1: 274 data rows (the pinned command). P2: `labs/comlab/comlab/core/lab_pipeline_aggregator.py:73`
  `_DEFAULT_LAMBDA_TOLERANCE = 0.05`.
- `$PY -I -c "import gaslab.contracts, gaslab.brettschneider, gaslab.validity_gates, obdlab.core.o2_normalizer"`:
  `imports ok`. `comlab.core.lab_pipeline_aggregator` also imports under `-I`.

## Readiness

- (a) Starting state matches the task: clean tree, named branch, BASE `8ea0ff80`, target files absent.
- (b) The test fails for the intended reason: before `check_case.py` exists, `test_check_case.py` fails at import
  (`ModuleNotFoundError: check_case`). Recorded below after the red run.
- (c) Decisive value derived by hand: for hc 100, co 0.5, co2 14.5, o2 0.5, nox 50, Brettschneider gives
  λ4 = 21.528475 / 21.4269915 = 1.004736, NOx term 25e-6 / 0.155 = 0.000161, λ = 1.004898 → `1.005`. Compared with
  `lambda_chem` in the test run.
- (d) No contradiction or missing decision prevents implementation. Open small choices are under Assumptions.
- (e) Teach-back: I write `check_case.py`, which prints one line per CSV row with nine PASS/FAIL/ABSENT checks
  (gas ranges, sample validity, chemical lambda against the analyser, OBD ranges and required PIDs, cranking carbon,
  no-fault consistency), using the GASLab and OBDLab code and bounds. The decisive check is 18+ green unit tests (one
  PASS and one FAIL per check) and a v6 run that exits 0 with 274 lines, each holding all nine checks.

## Assumptions worked past

- Bounds are imported, not typed: OBD ranges from `OBDLivePayload.model_fields[...].metadata` (`Ge`/`Le`), O2 volts
  from `obdlab.core.o2_normalizer._PID_MIN_VOLTAGE`/`_PID_MAX_VOLTAGE`, the analyser lambda range from
  `GasLabPayload.model_fields["lambda_measured"].metadata`, the tolerance from
  `comlab.core.lab_pipeline_aggregator._DEFAULT_LAMBDA_TOLERANCE`. The C_CRANK decision calls
  `gaslab.validity_gates.dilution_gate`; its 6.0 floor shows only in the detail text, cited to `validity_gates.py`.
- A non-blank, non-numeric cell (v6 `maf` is `-` on 18 rows, for example `EXT-203`) counts as present. In O_RANGE it
  is FAIL (`maf='-' not a number`), so the auditor sees it. In a gas set it is a G_RANGE FAIL (`ValueError`).
- `hc` and `nox` round with Python `round()` (half to even) before `int`, as R2 says "rounded to int".
- `sample_validity` never returns `BORDERLINE` (`triangle_gate` collapses it to VALID). If it did, it is PASS: R2
  names only `INVALID` as FAIL.
- G_RANGE with all five gases present and `lambda_analyser` blank is PASS; the detail says `lambda_analyser blank`.
- O_REQUIRED with none of its nine trigger columns present is ABSENT (all inputs blank).
- C_NOFAULT, C_CRANK and the ABSENT checks carry a short detail (family or symptom) so the auditor sees why.
- `--case` not found: a message on stderr, exit 2, no stdout line.

## Interfaces

- `check_row(row: dict[str, str]) -> list[tuple[str, str, str]]`: nine `(name, status, detail)` in R2 order. Raises
  only on an unexpected defect; `main` turns that into `<case_id> | ERROR (<text>)` and exit 1.
- `format_line(case_id: str, checks: list[tuple[str, str, str]]) -> str`: the R3 line.
- `main(argv: list[str] | None = None) -> int`: R4 CLI; exit 0, 1 (a row errored) or 2 (`--case` absent).
- Approach chosen: one pure function per check, fed parsed floats. Rejected: building `OBDLivePayload` to validate
  OBD ranges, because it needs fields the CSV does not hold and stops at the first error, so it names one column only.

## Red gate

Before `check_case.py` existed: `PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q test_check_case.py`
→ `E ModuleNotFoundError: No module named 'check_case'`, `1 error in 0.57s` (the intended reason). The hand value of
readiness (c) is pinned by `test_lambda_chem_matches_hand_value` (1.004898, abs 1e-6): green.

## VERIFICATION GATE

Run from `C:/4DApp/repo` in Git Bash, after commit `4774c208`.
- Step 1: `31 passed in 0.75s`. No `failed`, no `error`. 31 >= 18 (18 PASS/FAIL pairs + 13 ABSENT, edge and CLI tests).
- Step 2: `exit 0`, `274` lines (= P1).
- Step 3: nine lines; each sums to 274 (copied into the RESULT).
- Step 4: one line, starts `CSV-001 | G_RANGE=PASS (`.
- Step 5: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-937.md` before commit 2 (this row's file). No line of a
  parallel row.
- Previous decisive failure absent: the red `ModuleNotFoundError` no longer occurs; the v6 run prints no `ERROR` line
  (`grep -c ERROR` → 0).
- Task-end gate: `py_compile` exit 0; `py -m ruff check` → `All checks passed!` on both files; `ruff --select S`:
  `check_case.py` clean, `test_check_case.py` 56 × S101 (pytest `assert`, expected in a test file); pyright
  `0 errors, 0 warnings`; import sanity `import ok`; `audit/tools/isolation.py` → `violations: 0`.
  `bash audit/tools/baseline.sh`: NOT RUN, because this row changes no code under `labs/` or `apps/*/wired|ui` and the
  task Verification does not name it.

Verdict: CLEAN.

## CODE REVIEW

- Scope: the commit touches only `check_case.py` and `test_check_case.py`, both in `### Files to touch ###`. No edit
  under `labs/` or `apps/wired/wired/`.
- Reuse (R1): `GasReading`, `lambda_chem`, `sample_validity`, `dilution_gate` imported. Every bound is imported: OBD
  ranges and the analyser lambda range from Pydantic field metadata, O2 volts from `_PID_MIN/MAX_VOLTAGE`, the
  tolerance from `_DEFAULT_LAMBDA_TOLERANCE`. The only typed bound text is `"6.0"` in the C_CRANK detail, with a comment
  that quotes `validity_gates.py`; the decision itself calls `dilution_gate`.
- Contracts: no payload field added. New names (`check_row`, `format_line`, `CHECK_NAMES`, `ALL_COLUMNS`) are read by
  `test_check_case.py`; the CLI is the consumer for the slice rows.
- Boundaries: the script imports gaslab, obdlab and comlab (the P2 tolerance); it lives under `apps/wired/`, where multi-lab imports are allowed.
- Tests: no network; the CLI tests write a temp CSV under `tmp_path`.
- Finding (not a defect of this row): O_REQUIRED is FAIL on 200 of 274 v6 rows, mostly `rpm` blank (227 blank rpm).
  That is the T-AUD-845 rule as R2 states it; the slice rows decide what to do with it.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck and baseline | 2026-12-15T13:22:08Z | 2026-12-15T13:23:28Z | 1.3 | ABSENT |
| implement and verify | 2026-12-15T13:23:28Z | 2026-12-15T13:26:51Z | 3.4 | ABSENT |
| finish (note, RESULT, commit 2) | 2026-12-15T13:26:51Z | 2026-12-15T13:27:46Z | 0.9 | ABSENT |
| total | 2026-12-15T13:22:08Z | 2026-12-15T13:27:46Z | 5.6 | ABSENT |

Minutes from `date -u -d <ts> +%s` differences (80 s, 203 s, 55 s; total 338 s against the 40 min estimate and 60 min stop rule). Context percentage is not visible to me: ABSENT.
