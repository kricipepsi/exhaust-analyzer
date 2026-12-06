# Result

## Status
completed

## Summary
Slice 1 of the v1 test retirement. No test in the four COMLab e2e files builds the v1 router any more. 17 tests
deleted (16 V1_ONLY + 1 MIXED); the 6 SHARED tests were converted to the default v2 aggregator, all 6 pass on v2,
and all 6 are KEPT. `test_diagnostic_engine.py` (8 tests, all in the slice) is deleted whole. Helpers and imports left
without a user are removed (R3). The slice checker prints `SLICE OK T-AUD-147 deleted 17 kept 6`; the COMLab suite
goes from 649 to 632 passed.

## Files changed
- `repo/labs/comlab/tests/e2e/test_delta_router_wiring.py` (MODIFY): 3 tests, `_aggregator`, `_controlled_registry`,
  `_RecordingSpan`, `_RecordingTracer`, imports `router_module` and `RegistryRow` removed.
- `repo/labs/comlab/tests/e2e/test_diagnostic_engine.py` (DELETE).
- `repo/labs/comlab/tests/e2e/test_pipeline_round_trip.py` (MODIFY): 2 tests removed, 4 converted.
- `repo/labs/comlab/tests/e2e/test_real_routing.py` (MODIFY): 4 tests and `_o2_circuit_dtc` removed, 2 converted.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-147.md` (CREATE, uncommitted).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-147.md` (CREATE, uncommitted).

Commit `896cf8e9` — 4 files, 6 insertions, 526 deletions.

## Commands executed
- First action (`git branch`, `git status --porcelain`, COMLab pytest) → `fix/T-AUD-147`, clean, `649 passed`.
- Preconditions loop → `checked`.
- Baseline step 1 / step 2 → `SLICE FAIL T-AUD-147 23 error(s)`; 23 `rg` hits.
- R2 run: the 6 converted SHARED node ids → `6 passed in 0.60s`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on the 3 kept files.
- `git add` (3 paths; deletion staged by `git rm`), `git commit` (4 explicit paths).
- Verification steps 1-3 and `git status --porcelain`.

## Validation evidence
- Step 1: last line `SLICE OK T-AUD-147 deleted 17 kept 6`, no `ERROR` line, exit 0 (was `SLICE FAIL T-AUD-147 23 error(s)`).
- Step 2: no output, `rg` exit 1 (was 23 hits).
- Step 3: `632 passed in 10.61s`; S − N = 649 − 632 = 17 = D.
- `git status --porcelain` after commit: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-147.md` (and this RESULT
  once written).
- ruff: `All checks passed!`. ruff S: only S101 (pytest `assert`). pyright: 8 errors, all pre-existing
  `tests.fixtures` import-symbol errors (the same 8 on the HEAD versions of these files).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 → `SLICE OK T-AUD-147 deleted 17 kept 6`; 17 + 6 = 23; no `ERROR` line |
| 2 | MET | step 2 → no output (exit 1) |
| 3 | MET | step 3 → `632 passed in 10.61s`, no failed/error/skipped; 649 − 632 = 17 ≥ D = 17 |
| 4 | MET | note `## Decisions — the 23 slice tests`: 23 rows, name, class, decision; no DELETED-ON-V2 rows, so no failure lines |

## Decisions the task did not specify
- Section banner comments (`ERR-SF-002 …`, `ERR-SF-001 …`, `Precedence …`) in `test_real_routing.py` removed with the
  tests they headed; they label nothing after the deletion.
- Module docstrings of `test_real_routing.py` and `test_pipeline_round_trip.py` left unchanged although they describe
  v1 subjects: R3 says change nothing else.
- The pipeline-file conversion was a `sed` over all 6 `use_v2_registry=False` lines; the 2 V1_ONLY tests among them
  were then deleted, so only the 4 SHARED tests carry the change.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
`git -C C:/4DApp/repo reset` is not needed for review; to undo, drop commit `896cf8e9` from `fix/T-AUD-147`
(e.g. `git revert 896cf8e9` on the branch). The note and RESULT are untracked files.

## Remaining risks or uncertainties
- For the pyright HEAD comparison I briefly wrote 4 `*.headcheck.py` scratch copies into `tests/e2e` and deleted them
  in the same command (should have been under `C:/4DApp/recheck/`). `git status --porcelain` confirmed no residue.
- `test_vpwr_enabled_full_pipeline_suppresses_sensor_bias` (KEPT): its assert `fault_code != "ERR-SF-001"` is
  vacuous on v2, because v2 codes have no `ERR-` prefix. Measured on this scenario: without the gate v2 gives
  `SF-002`; with the gate it gives `SF-002` and bias verdict `None`. The other assert
  (`o2_sensor_bias_verdict is None`) still tests the gate. R2 forbids changing an assert, so the test is kept as is.
  The reviewer can decide on a follow-up.
- Base for the log: the task names no base commit; the branch tip before this task was `b8f15f65` (Cowork's
  pre-author commit), on top of `fix/T-AUD-145` (`8bbe1316`).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-147
$ git -C C:/4DApp/repo log --oneline b8f15f65..HEAD
896cf8e9 test(T-AUD-147): retire v1 router from the four COMLab e2e test files
```
