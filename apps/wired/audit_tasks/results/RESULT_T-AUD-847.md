# Result

## Status
completed

## Summary
T-AUD-674 D16 fixed. `_safe_float` in `labs/obdlab/obdlab/core/trim_vector_aggregator.py` now calls the existing
`_require_finite_number` (imported from `obdlab.core.pid_ingestion_validator`, as the triage row directs), so bool and
non-finite trims raise `PIDValidationError`. Bank 2 now goes through `_safe_float`, as bank 1 does, so integer bank-2
trims give `float`. Probe D16: `REPRO` on BASE, `NOREPRO D16` after.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline d7107e7f..HEAD   (before commit 2)
b3a6ec35 fix(T-AUD-847): trim aggregator coerces bank 2 and rejects bool/NaN trims (T-AUD-674 D16)
```
Commit 2 (this RESULT and the progress note) follows on the same branch.

## Files changed
- `repo/labs/obdlab/obdlab/core/trim_vector_aggregator.py` (MODIFY, +4/-2: one import, bank-2 sum through `_safe_float`, one guard call, docstring)
- `repo/labs/obdlab/tests/test_t_aud_674_d16.py` (CREATE, 5 tests)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-847.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-847.md` (CREATE)

## Commands executed
- First action and Preconditions (clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `d7107e7f`, `checked`).
- Verification steps 1-4 on BASE and after the fix (see below).
- Red run: `cd labs/obdlab && pytest -p no:cacheprovider -q tests/test_t_aud_674_d16.py` → `5 failed`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both .py files.
- Deployed-layout import `from wired import diagnose` → `import-ok`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 probe D16 | `REPRO D16 b1_type=float,b2_type=int,bool_nan_result=nan ...` | `NOREPRO D16` |
| 2 obdlab | `602 passed in 1.98s` | `615 passed in 2.83s` (602 + 5 this row + 8 parallel-row tests d10/d12), no failed/error |
| 3 apps/wired | `284 passed in 55.36s` | `284 passed in 44.92s` |
| 4 git status | empty | no line for this row's files; only parallel-row files (below) |

The previous decisive failure is gone. On BASE, `test_int_bank2_trims_give_float` failed with
`E AssertionError: assert <class 'int'> is float`; after the fix it passes. One intermediate full obdlab run
printed `3 failed, 607 passed` while a parallel row was between its red tests and its fix. A rerun with `-rf`
printed `615 passed` and no FAILED line.

Lint and type checks: ruff clean. `--select S` gives 4 × S101 (`assert` in the test), which matches the sibling-test
convention (`test_t_aud_674_d9.py`: 8 × S101). pyright `0 errors`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 above: `NOREPRO D16`; `615 passed`, no failed/error; `284 passed`; no line for this row's files |
| 2 | MET | Red run on BASE code: `E AssertionError: assert <class 'int'> is float` in `test_int_bank2_trims_give_float` (the R1 reason: raw int bank-2 sum); the bool/NaN cases failed with `DID NOT RAISE PIDValidationError` |
| 3 | MET | `git show --stat b3a6ec35`: only `trim_vector_aggregator.py` and `tests/test_t_aud_674_d16.py`; commit 2 holds only the note and this RESULT |

## Decisions the task did not specify
- Base obdlab count: 602 (the First-action count), not the `590` "at authoring", per Verification step 2's wording.
- The bank-2 explicit None checks (with their own messages) stay before `_safe_float`, so the None error text for bank 2 is unchanged.
- The test also covers bank-1 bool/NaN (the probe's case) and bank-2 bool/NaN. Both paths go through the changed `_safe_float`.
- Side effect: `_safe_float` now rejects non-numeric values such as str (`float("1")` accepted them before). This is the behaviour of the reused helper the triage row named. The `translate` path validator already rejects these.
- Mutant run: reverting R1 restores the BASE file, so the recorded BASE red run is the mutant evidence. No separate revert was made.
- `audit/tools/baseline.sh`: NOT RUN. The task's Verification does not name it, and both suites that cover the touched file were run.

## Pre-existing changes preserved
None existed at baseline. Parallel-row files that appeared during the session are untouched and unstaged:
` M labs/obdlab/obdlab/core/pid_ingestion_validator.py`, ` M labs/obdlab/obdlab/core/sensor_signal_translator.py`,
`?? labs/obdlab/tests/test_t_aud_674_d10.py`, `?? labs/obdlab/tests/test_t_aud_674_d12.py`,
`?? apps/wired/audit_tasks/progress_notes/T-AUD-843.md`, `T-AUD-844.md`, `T-AUD-844.blocker.json`, `T-AUD-851.md`,
`T-AUD-851.blocker.json`, `?? apps/wired/audit_tasks/results/RESULT_T-AUD-851.md`.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> b3a6ec35` on the task branch (no push was made).

## Remaining risks or uncertainties
- The obdlab after-count of 615 includes parallel-row tests. This row's own tests alone: `pytest -q tests/test_t_aud_674_d16.py tests/unit/test_trim_vector_aggregator.py` → `12 passed`.
- The parallel row editing `pid_ingestion_validator.py` adds `_require_integral` and leaves `_require_finite_number` unchanged (checked with `git diff`). A later change to that helper changes this aggregator's behaviour too.
- `## Time` context column is ABSENT (no context meter available to the session).
