# Result

## Status
completed

## Summary
`lab_pipeline_aggregator.py` now passes the gas `lambda_measured` to `select_perception_lambda` only when `request.obd_live_data is None`. A present OBD channel with a frozen (`None`) lambda makes the perception detector inert instead of comparing the analyser with itself. Probe D6 flips `REPRO D6` → `NOREPRO D6`. The no-OBD fallback (T-FX-7) is pinned by a test.

## Files changed
- `repo/labs/comlab/comlab/core/lab_pipeline_aggregator.py` (the `select_perception_lambda(` call only, +6/-1)
- `repo/labs/comlab/tests/unit/test_t_aud_671_d6_cold_obd_no_fallback.py` (new, 2 tests)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-791.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-791.md` (new)

## Commands executed
- First action, Preconditions, Verification steps 1-3 as written in the task.
- `pytest -q tests/unit/test_t_aud_671_d6_cold_obd_no_fallback.py` (red before R1, green after).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on both .py files.
- Import sanity (`from wired import diagnose`), `audit/tools/isolation.py`.
- Triage of the suite failure: R1 hunk reverted via `git diff > recheck/T-AUD-791/r1.patch` + `git restore`, failing test file rerun, `git apply` back.

## Validation evidence
- Step 1 BASE: `REPRO D6 cold_obd+lambda_measured bias='O2_SENSOR_BIASED_LOW' verdict=SF-002(0.95) vs bias=None verdict=CF-001(0.901)`
- Step 1 after: `NOREPRO D6 bias=None verdict_lm=CF-001 verdict_no=CF-001` (previous decisive failure, the SF-002 bias verdict, is absent).
- Step 2: `1 failed, 1107 passed, 5 skipped in 9.57s`. The failure `registry/tests/test_t_aud_110_override_dtc_gating.py::test_c9_and_c5_overrides_honour_dtc_gating[pids1-NF-002-dtcs1-True]` remains with R1 reverted (`1 failed, 14 passed`); it lies in the C9 override that the parallel row T-AUD-792 is editing in the uncommitted `registry/integration_shim.py`.
- New module: `2 passed`. Red on BASE: `1 failed, 1 passed` (`assert 'O2_SENSOR_BIASED_LOW' is None`).
- Step 3: only the T-AUD-792 lines remain (see Pre-existing changes preserved).
- ruff: `All checks passed!`; ruff S: 2 × S101 on test `assert` (pytest idiom). pyright: 1 error at `lab_pipeline_aggregator.py:346`, identical line at BASE (pre-existing). Import sanity `import ok`; isolation `violations: 0`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `NOREPRO D6 bias=None verdict_lm=CF-001 verdict_no=CF-001` |
| 2 | MET for this row (suite has 1 failure not caused by it) | new module `2 passed`; suite `1 failed, 1107 passed, 5 skipped`, the 1 failure reproduces with R1 reverted and belongs to parallel row T-AUD-792's work area |
| 3 | MET for this row's commits | `git diff 477a4501 HEAD --stat` lists only the 4 Files-to-touch paths. `git diff 477a4501 --stat` (worktree) also lists `labs/comlab/registry/integration_shim.py`, the uncommitted T-AUD-792 change, left alone |

## Decisions the task did not specify
- Criterion 2 reads "Step 2 passes"; the suite has 1 failure not from this row. I triaged it by reverting R1 (git-only) and recorded it as a cited finding instead of blocking, because the code under this row is correct and the cause lies in a parallel row's uncommitted file.
- Criterion 3: read as this row's committed range, since `git diff $BASE` without `HEAD` includes the parallel row's worktree edit.
- The test builds an `OrchestratorInboundRequest` and runs `LabPipelineAggregator().process()` (aggregator-level, where R1 lives) rather than calling `diagnose()`; reads `performance_analytics.o2_sensor_bias_verdict`, the field the probe reads.
- Kept `pytest` `assert` despite ruff S101, matching every neighbour test.
- `audit/tools/baseline.sh` NOT RUN: the task's Verification does not name it.

## Pre-existing changes preserved
Parallel row T-AUD-792 (same branch), untouched: `M labs/comlab/registry/integration_shim.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-792.md`, `?? labs/comlab/registry/tests/test_t_aud_792_c9_dtc_block.py`.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for the two T-AUD-791 commits on `audit-T-AUD-fixes-20261211`, or `git restore --source 477a4501 labs/comlab/comlab/core/lab_pipeline_aggregator.py` and remove the new test.

## Remaining risks or uncertainties
- The fixture `tests/fixtures/mock_obd_lab.py::no_obd_channel` models a "no OBD" car as an OBD dict with `normalized_obd_lambda=None`. After R1 such input no longer falls back to the gas lambda. No current test feeds it with a gas `lambda_measured` to the aggregator (suite green apart from the cited failure), but its docstring now describes the pre-R1 behaviour. Out of this row's write scope.
- Pre-existing pyright error at `lab_pipeline_aggregator.py:346`.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 477a4501..HEAD
<this docs commit, amended to hold this log; see `git log -1`> docs(T-AUD-791): progress note and result
657ef5ae fix(T-AUD-791): no gas lambda fallback when OBD channel present with None lambda
```

## Recheck after the parallel commit (2026-12-14T12:07:42Z)
T-AUD-792 committed `ce5a7f0d` (`registry/integration_shim.py`, `registry/tests/test_t_aud_792_c9_dtc_block.py`) between this row's two commits. Rerun: step 1 `NOREPRO D6 bias=None verdict_lm=CF-001 verdict_no=CF-001`; step 2 `1 failed, 1107 passed, 5 skipped`, same failure `test_t_aud_110_override_dtc_gating.py::test_c9_and_c5_overrides_honour_dtc_gating[pids1-NF-002-dtcs1-True]`, now inside T-AUD-792's committed C9 change (that row has a `T-AUD-792.blocker.json`). Step 3: only `?? progress_notes/T-AUD-792.blocker.json` and `?? progress_notes/T-AUD-792.md` remain, both T-AUD-792's. Final log: this row's commits are `657ef5ae` (fix) and the docs commits on top of `ce5a7f0d`; `git log --oneline 477a4501..HEAD` also lists `ce5a7f0d` (T-AUD-792).
