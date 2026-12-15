# Result

## Status
completed

## Summary
`apps/wired/audit_tasks/testcsv_v7/check_case.py` reads a v6 or v7 test CSV. For each row it prints one line with the
nine R2 checks (PASS, FAIL or ABSENT, with formula and values), in R2 order and R3 format. The checks call the lab
code (`GasReading`, `lambda_chem`, `sample_validity`, `dilution_gate`) and imported lab bounds. The script gives no
verdict and changes no case. `test_check_case.py` holds 31 tests: one PASS and one FAIL fixture per check (18), each
with a hand derivation, plus ABSENT, v7, CLI and R3 golden-field tests.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/check_case.py` (CREATE, commit 1 `4774c208`)
- `repo/apps/wired/audit_tasks/testcsv_v7/test_check_case.py` (CREATE, commit 1 `4774c208`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-937.md` (CREATE, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-937.md` (CREATE, commit 2)
- `recheck/scratch/check_case_v6.txt` (RUNTIME, outside the clone, Verification step 2)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` → `audit-T-AUD-fixes-20261211`,
  `git rev-parse --short HEAD` → `8ea0ff80` (BASE).
- Preconditions loop → `checked`; P1 command → `274`; P2 grep → line 73.
- Red: `pytest -q test_check_case.py` before the code → `ModuleNotFoundError: No module named 'check_case'`.
- Verification steps 1-5 exactly as written in the task (output below).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`,
  `$PY -m py_compile`, import sanity, `$PY audit/tools/isolation.py`.

## Validation evidence
Step 1: `31 passed in 0.75s` (no `failed`, no `error`).

Step 2: `exit 0`, then `274`.

Step 3 (each line sums to 274):
```
G_RANGE      22 G_RANGE=ABSENT       5 G_RANGE=FAIL     247 G_RANGE=PASS
G_RANGE_2500     243 G_RANGE_2500=ABSENT      31 G_RANGE_2500=PASS
G_VALIDITY      27 G_VALIDITY=ABSENT      29 G_VALIDITY=FAIL     218 G_VALIDITY=PASS
G_LAMBDA      33 G_LAMBDA=ABSENT      39 G_LAMBDA=FAIL     202 G_LAMBDA=PASS
G_LAMBDA_2500     243 G_LAMBDA_2500=ABSENT       7 G_LAMBDA_2500=FAIL      24 G_LAMBDA_2500=PASS
O_RANGE      33 O_RANGE=ABSENT      39 O_RANGE=FAIL     202 O_RANGE=PASS
O_REQUIRED      33 O_REQUIRED=ABSENT     200 O_REQUIRED=FAIL      41 O_REQUIRED=PASS
C_CRANK     273 C_CRANK=ABSENT       1 C_CRANK=PASS
C_NOFAULT     238 C_NOFAULT=ABSENT      28 C_NOFAULT=FAIL       8 C_NOFAULT=PASS
```

Step 4:
```
CSV-001 | G_RANGE=PASS (hc=12.0, co=0.1, co2=15.2, o2=0.3, nox=25.0; lambda_analyser=1.0) | G_RANGE_2500=ABSENT (blank: hc_2500, co_2500, co2_2500, o2_2500, nox_2500; lambda_2500 blank) | G_VALIDITY=PASS (VALID; co+co2+o2=0.1+15.2+0.3=15.6; co+co2=15.3) | G_LAMBDA=PASS (lambda_chem=1.011; lambda_analyser=1.000; diff=0.011; tol=0.05) | G_LAMBDA_2500=ABSENT (lambda_2500 blank) | O_RANGE=PASS (ect=80, stft_b1=0.0, ltft_b1=2.0, obd_lambda=1.0) | O_REQUIRED=FAIL (missing: rpm) | C_CRANK=ABSENT (primary_symptom=blank) | C_NOFAULT=FAIL (no_fault; FAIL in O_REQUIRED)
```

Step 5: after commit 1, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-937.md` (this row's, committed in
commit 2). No parallel-row lines.

Previous decisive failure absent: no `ModuleNotFoundError`; `grep -c ERROR` on the v6 output → `0`.

Other gates: ruff `All checks passed!` (both files); ruff S: `check_case.py` clean, test file 56 × S101 (pytest
`assert`); pyright `0 errors, 0 warnings, 0 informations`; py_compile exit 0; import sanity `import ok`;
isolation `violations: 0`. `audit/tools/baseline.sh`: NOT RUN (no lab or app code changed; not in Verification).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-5 above, each prints its after-state |
| 2 | MET | `31 passed`; 18 PASS/FAIL tests, one pair per R2 check (`test_g_range_pass`/`_fail_gas` … `test_c_nofault_pass`/`_fail`) |
| 3 | MET | `git -C repo diff --name-only 8ea0ff80..HEAD` lists only the four Files-to-touch paths |

## Decisions the task did not specify
- A non-blank, non-numeric cell counts as present. In O_RANGE it is FAIL (`maf='-' not a number`, 18 v6 rows such as
  `EXT-203`); in a gas set it is a G_RANGE FAIL. Reason: the task says to print more of what the auditor needs. If
  Cowork rules `-` to mean blank, the change is one line in `_obd_range`.
- `hc`/`nox` are rounded with Python `round()` (half to even), then cast with `int`.
- `BORDERLINE` cannot come out of `sample_validity`. If it did, it would be PASS, because R2 names only `INVALID` as FAIL.
- G_RANGE with all five gases present and `lambda_analyser` blank is PASS (`lambda_analyser blank` in the detail).
- O_REQUIRED with none of its nine trigger columns present is ABSENT. O_RANGE with only a skipped WIDEBAND upstream
  voltage is ABSENT (`not checked (WIDEBAND_LINEAR)`).
- A `lambda_analyser` that is present but not a number makes G_RANGE FAIL.
- ABSENT and PASS checks also print a short detail (blank columns, symptom, family, checked values).
- Number format in formulas: `f"{round(x, 6):g}"` (so `5.0` prints `5`); lambda values to 3 decimals as R2 says.
- The tolerance is imported from `comlab.core.lab_pipeline_aggregator._DEFAULT_LAMBDA_TOLERANCE` (P2), not typed.
- `--case` not found: stderr message, no stdout line, exit 2.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git -C repo revert <commit 2> 4774c208` (or drop the two commits before a push).
The runtime file `recheck/scratch/check_case_v6.txt` is outside the clone.

## Remaining risks or uncertainties
- O_REQUIRED is FAIL on 200 of 274 v6 rows (227 rows have a blank `rpm`). It is in 18 of the 28 C_NOFAULT
  FAIL details. That is R2 (T-AUD-845) as written. The slice rows decide whether a blank `rpm` is a FIX.
- 19 v6 rows have `obd_lambda` outside 0.7-1.3. Five G_RANGE FAILs: two rows with `hc` above 20000 ppm, and three
  with `lambda_analyser` above 2.0, two of them free-air rows (`o2=20.9`, λ 2.5). This is data for the slice rows; no
  lab bound looked wrong.
- The script imports private lab constants (`_PID_MAX_VOLTAGE`, `_DEFAULT_LAMBDA_TOLERANCE`), as R1 asks. A rename
  in a lab breaks the import loudly, not silently.

## Git
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 8ea0ff80..HEAD   (run before commit 2)
4774c208 feat(T-AUD-937): check_case.py calculation check for test-CSV cases, with 31 tests
```
Commit 2 (`docs(T-AUD-937): progress note and RESULT`) adds this file and the note on the same branch; its sha is not
known inside the file it commits. Time: 2026-12-15T13:22:08Z to 13:27:46Z, 338 s (5.6 min); detail in the note.
