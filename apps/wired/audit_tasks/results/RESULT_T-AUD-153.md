# Result

## Status
completed

## Summary
Slice 4 of the v1 test retirement (tests 1-31 of `labs/comlab/tests/unit/test_fault_atlas_router.py`). I deleted the
3 V1_ONLY `_prune_candidates` tests (R1). I added a module fixture `router_v2`, the v2 construction (R2a, the same form
as T-AUD-152), beside `router`, and moved the 5 fixture-based SHARED tests onto it. All 5 pass on v2, so they are KEPT.
The 23 `TestOperatorEvaluator` SHARED tests call the static `FaultAtlasRouter.evaluate_operator` and build no router,
so they are KEPT unchanged. D = 3, K = 28, DELETED-ON-V2 = 0. Step 1 now prints `SLICE OK T-AUD-153 deleted 3 kept 28`.

## Files changed
- `repo/labs/comlab/tests/unit/test_fault_atlas_router.py` (MODIFY, commit `017c637a`, 17+/53−)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-153.md` (CREATE, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-153.md` (CREATE, uncommitted)

## Commands executed
- First action (branch, status, COMLab suite) → `fix/T-AUD-153`, clean, `574 passed in 10.37s` (S = 574).
- Preconditions loop → `checked`, no `MISSING`.
- `v1_slice_check.py T-AUD-153` before the edit → `SLICE FAIL T-AUD-153 8 error(s)` (= P1).
- `pytest -q tests/unit/test_fault_atlas_router.py -k "registry or remediation or TestOperatorEvaluator"` →
  `31 passed, 69 deselected`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on the edited file
  and on a HEAD copy under `C:/4DApp/recheck/T-AUD-153/`.
- `### Verification ###` steps 1-3 (output below).

## Validation evidence
```
# 1.
deleted tests/unit/test_fault_atlas_router.py::test_prune_keeps_matching_horizon (V1_ONLY)
deleted tests/unit/test_fault_atlas_router.py::test_prune_removes_wrong_chemistry (V1_ONLY)
SLICE OK T-AUD-153 deleted 3 kept 28
# 2.
0
# 3.
571 passed in 9.75s
?? apps/wired/audit_tasks/progress_notes/T-AUD-153.md
```
The previous decisive failure (`SLICE FAIL T-AUD-153 8 error(s)`, 8 `ERROR` lines) is gone: step 2 counts 0 `ERROR`
lines. ruff: `All checks passed!`. ruff S: 264 × S101 only (HEAD: 267 × S101). pyright: 6 errors, the same 6 as on HEAD
(`maf_status`/`map_status` call args, lines 1331-1369, outside this slice).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 last line `SLICE OK T-AUD-153 deleted 3 kept 28`; 3 + 28 = 31; no `ERROR` line |
| 2 | MET | step 2 prints `0` |
| 3 | MET | step 3 `571 passed in 9.75s`, no failed/error/skipped; S − N = 574 − 571 = 3 ≥ D = 3 |
| 4 | MET | note `## Decisions — the 31 tests`: 31 rows, name, class, decision (no DELETED-ON-V2, so no failure lines) |

## Decisions the task did not specify
- The 23 `TestOperatorEvaluator` tests: SHARED, but they reach no v1 switch (static method). Nothing to convert, so I
  left them unchanged and recorded them as KEPT. The checker already printed `kept` for them before the edit.
- `router_v2` has no docstring. This copies the T-AUD-152 fixtures (`test_symptom_prior.py:48`,
  `test_tag_discriminator.py:27`).
- I deleted the `_prune_candidates` section header with its 3 tests, because the section is now empty.
- Goal says step 2 prints "nothing", but criterion 2 and Verification say `0`. I used `0`, because `grep -c` prints that.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
`git -C C:/4DApp/repo revert 017c637a` on `fix/T-AUD-153` (or drop the branch). Delete the note and this RESULT.

## Remaining risks or uncertainties
- After the edit, no test covers v1 `_prune_candidates`. This is intended: T-AUD-148 removes the v1 code.
- The 6 pyright errors were there before this task. This task did not fix them.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-153
$ git -C C:/4DApp/repo log --oneline d2e3b1ac..HEAD
017c637a test(T-AUD-153): retire v1 router from tests 1-31 of test_fault_atlas_router.py
```
