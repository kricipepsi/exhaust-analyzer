# Result

## Status
completed

## Summary
The delta engine now labels an untrusted operating-point pair `degradation_mode="SINGLE_POINT"`. Before, it used
`FULL_FUSION` (T-AUD-774 D4). One line changed in `labs/comlab/comlab/analytics/delta_engine.py:216`. The NEW test
`labs/comlab/tests/test_t_aud_774_d4.py` pins it. Probe D4 changed from REPRO to NOREPRO.

Branch: `audit-T-AUD-fixes-20261211` (`git -C repo branch --show-current`).
`git -C repo log --oneline 4b135685..HEAD` at commit 1 (parallel rows' commits are interleaved on the shared branch):
```
1299e7e9 fix(T-AUD-897): delta engine labels an untrusted pair SINGLE_POINT (T-AUD-774 D4)
ec25aaf0 test(T-AUD-890): R3 re-pin test_rule_engine::test_coc_lambda_clamped_to_sane_floor_ceiling ...
467ad794 docs(T-AUD-905): progress note and RESULT
```
This row's commits: `1299e7e9` (code + test) and the docs commit that adds this file.

## Files changed
- `repo/labs/comlab/comlab/analytics/delta_engine.py` (1 line: `FULL_FUSION` -> `SINGLE_POINT` in the untrusted return)
- `repo/labs/comlab/tests/test_t_aud_774_d4.py` (NEW, 2 tests)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-897.md` (NEW)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-897.md` (NEW)

## Commands executed
- First action and Preconditions (see the note, `## Baseline`).
- Verification steps 1-3 on BASE `4b135685` and after the fix.
- `pytest -p no:cacheprovider -q tests/test_t_aud_774_d4.py` on BASE (red gate).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both .py files.

## Validation evidence
- Step 1: base `REPRO D4 untrusted pair degradation_mode='FULL_FUSION' vs 'SINGLE_POINT' ...`; after
  `NOREPRO D4 trusted=False degradation_mode='SINGLE_POINT'`.
- Step 2: base `1278 passed, 5 skipped`; after `1280 passed, 5 skipped in 18.49s` (base + 2 NEW). No failed, no error.
- Step 3: after commit, no line for this row's code or test files. Remaining lines belong to parallel rows (below).
- Red gate on BASE: `E AssertionError: assert 'FULL_FUSION' == 'SINGLE_POINT'` (`1 failed, 1 passed`).
- ruff `All checks passed!`; pyright `0 errors, 0 warnings, 0 informations`; ruff S: 5x S101 on test asserts only.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 after-state as above |
| 2 | MET | `test_untrusted_pair_is_single_point` fails on BASE with `assert 'FULL_FUSION' == 'SINGLE_POINT'`; guard passes on BASE |
| 3 | MET | `git show --stat 1299e7e9`: only `delta_engine.py` and `tests/test_t_aud_774_d4.py`; no R3 re-pin |

## Decisions the task did not specify
- Guard test `test_untrusted_pair_stays_inert` (present, `UNTRUSTED`, confidence 0.0): it proves the fix keeps the
  untrusted path inert.
- The test file is `tests/test_t_aud_774_d4.py` per R2, not `tests/test_delta_engine.py` as the triage row says. The task binds.
- Mutant evidence is the BASE run: BASE is R1 reverted, so I did not run a separate revert in the shared tree.
- Base suite count 1278, not the authored 1273: parallel rows added tests before this row.

## Pre-existing changes preserved
Parallel-row lines left untouched in `git status --porcelain`: ` M apps/ui/tests/test_t_aud_10d_result_panels.py`,
` M apps/ui/ui_payload.py`, ` M labs/comlab/comlab/schemas/vocabulary.py`, `?? apps/ui/tests/test_t_aud_671_d14.py`,
`?? apps/wired/audit_tasks/progress_notes/T-AUD-887.md`, `?? apps/wired/tests/test_t_aud_676_d3.py`
(` M labs/gaslab/tests/unit/test_rule_engine.py` was in the base listing and was later committed by T-AUD-890).

## Rollback
`git -C repo revert 1299e7e9` on the task branch (and the docs commit for the note and RESULT).

## Remaining risks or uncertainties
- The comlab suite ran with a parallel row's uncommitted `labs/comlab/comlab/schemas/vocabulary.py` change in the tree.
- `OBD_VOCABULARY.md` and the claim registers were not touched (out of scope; Cowork resyncs).
