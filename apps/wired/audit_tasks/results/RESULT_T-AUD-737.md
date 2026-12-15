# Result

## Status
completed

## Summary
`test_csv_cases_dtclab` now runs DTCLab for all 194 CSV rows. The 64 rows with no DTCs and no freeze-frame core used to `return` early. They now call `run_sanitize([], freeze_frame={})` and assert the empty-input contract. DTCLab raises `FreezeFrameIncompleteError`, and its `missing` list holds all 12 mandatory PIDs (R1, raising branch). `_build_ff_from_row` returns `{}` instead of `None` for rows with no FF core. The probe counts that return value (soft finding 1 in the blocker record).

## Files changed
- `labs/dtclab/tests/test_cases.py` (commit 1, `0dcca9e4`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-737.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-737.blocker.json` (soft-only record, `stopped: false`), `apps/wired/audit_tasks/results/RESULT_T-AUD-737.md` (commit 2)

Updated in place (R2): `test_csv_cases_dtclab`. Every old assertion is kept.

## Commands executed
- First action and preconditions, as written.
- `PYTHONUTF8=1 timeout -k 5 300 $PY -I -B audit/recheck_20261213/probes_P1-P5/F-P3-3.py`
- `(cd labs/dtclab && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q)`. I used 290 s, not 600 s, to stay under the 5-minute limit; the run takes about 5 s.
- `pytest -q tests/test_cases.py -k noff_nodtc`, an in-memory mutant check, py_compile, ruff, ruff `--select S`, pyright, and import sanity.
- `validate_blocker_record.py` → `OK`.

## Validation evidence
- Step 1: BASE `early-return (no DTCLab code run) 64` → now `0; e.g. []`.
- Step 2: BASE `599 passed` → now `599 passed in 4.99s`, with no failed or error.
- Case-1 rows: `64 passed, 130 deselected`. Mutant (`run_sanitize` → `(None, None)`) is killed: `expected FreezeFrameIncompleteError, got payload`.
- Step 3: after commit 2, there is no line for this row's files (see Pre-existing changes).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | probe prints `early-return (no DTCLab code run) 0` |
| 2 | MET | `599 passed in 4.99s` |
| 3 | MET (committed scope) | `git diff 8f26aef1 HEAD --stat` → only `labs/dtclab/tests/test_cases.py` plus commit 2's note, blocker record and result. The literal working-tree `git diff $BASE --stat` also lists the parallel rows' uncommitted files, named below. |

## Decisions the task did not specify
- The probe counts `_build_ff_from_row(r) is None`, so a test-body-only edit cannot print 0. The helper now returns the empty raw FF `{}`, and the case 2/3 guards test truthiness. Recorded as a soft UNSATISFIABLE finding.
- Empty-input contract: DTCLab raises on `([], {})` before routing. So the test asserts the typed error and the full `missing` set, not "no confirmed codes, no routing tags".
- Base suite count is 599, not 594 (soft STATE-MISMATCH). I accepted 599 as the base.
- I committed the `.blocker.json` with the note, so this row leaves no untracked file.

## Pre-existing changes preserved
Parallel rows' files, not touched: `labs/comlab/comlab/config/proposals/{entries,proposals}.yaml`, `labs/comlab/tests/integration/test_truth_perception.py` (staged `D`), `labs/comlab/tests/unit/test_vocabulary_sae_iso_conformance.py`, `labs/comlab/registry/docs/case_library.html` (seen once), `labs/obdlab/obdlab/core/{analytics_preconditions,pid_ingestion_validator,sensor_signal_translator,ve_engine}.py`, `labs/obdlab/obdlab/schemas/{payload,vocabulary}.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-{706,744}.md`.
Incident: my first commit `7c0943f2` also took the other row's staged deletion of `test_truth_perception.py`. I undid it with `git reset --soft HEAD~1` on the task branch (the index was kept, so the deletion is still staged for its owner). Then I recommitted with a pathspec as `0dcca9e4`. Nothing was pushed.

## Rollback
`git -C repo revert <commit-2> 0dcca9e4` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Probe F-P3-3 depends on the helper's return value, not on the test's control flow. A later edit could restore an early return while `{}` stays, and the probe would not see it.
- pyright reports 5 errors on the unchanged `from tests.conftest import` lines. They come from how pyright resolves the `tests` package, not from this change.
- Parallel rows stage files into the shared index. Commits on this branch should use a pathspec (`git commit -- <paths>`).

## Branch and log
```
audit-T-AUD-fixes-20261211
0dcca9e4 test(T-AUD-737): dtclab CSV cases run DTCLab on the 64 no-code/no-FF rows and assert FreezeFrameIncompleteError (F-P3-3)
c20735ea docs(T-AUD-737): progress note, soft blocker record and result (amended to record this line; final sha: `git log --oneline 8f26aef1..HEAD`)
```
