# Result

## Status
partial

## Summary
C9 `_health_confirmation_state` now returns `SENSOR_HEALTH_UNPROVEN_ABSTAIN` when the C9 block is present and the car
has a confirmed, pending or permanent DTC, or `active_mil is True` (R1). `_Observation` has two new fields,
`permanent_dtcs` and `active_mil`, filled from `dtc_lab_output` (R2). Probe D1 now prints `NOREPRO D1`, and the 5 NEW
tests pass. **Criterion 2 is NOT MET:** R1 makes one existing case in
`registry/tests/test_t_aud_110_override_dtc_gating.py:75` fail (`NF-002` + confirmed `P0171` under C9 health,
expected to fire). That file is not in `### Files to touch ###`, so I did not edit it. Soft blocker record:
`progress_notes/T-AUD-792.blocker.json` (validator `OK`).

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 477a4501..HEAD
<this commit> docs(T-AUD-792): progress note, result, blocker record
82836170 docs(T-AUD-791): progress note and result
ce5a7f0d fix(T-AUD-792): C9 abstains on a confirmed, pending or permanent DTC or the MIL on
657ef5ae fix(T-AUD-791): no gas lambda fallback when OBD channel present with None lambda
```

## Files changed
- `labs/comlab/registry/integration_shim.py`: `_Observation` (+2 fields), `_build_observation` (+2 docstring lines, +5 code lines), `_health_confirmation_state` (+4 lines).
- `labs/comlab/registry/tests/test_t_aud_792_c9_dtc_block.py` (NEW, 5 tests).
- `apps/wired/audit_tasks/progress_notes/T-AUD-792.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-792.blocker.json`, `apps/wired/audit_tasks/results/RESULT_T-AUD-792.md`.

## Commands executed
- First action: `git status --porcelain` (empty), branch `audit-T-AUD-fixes-20261211`, BASE `477a4501`. Preconditions: `checked`.
- Probe on BASE: `REPRO D1 fault_code=NF-001 confidence=0.93 is_fault=False ...`.
- Red run of the NEW module on BASE: `4 failed, 1 passed`.
- Verification steps 1-3, py_compile, ruff, ruff `--select S`, pyright, import sanity, `audit/tools/isolation.py`.
- `git stash push -- integration_shim.py` / `pop` to run T-AUD-110 on BASE code (`15 passed`) against the change (`1 failed, 14 passed`).
- Commit 1 `ce5a7f0d fix(T-AUD-792): C9 abstains on a confirmed, pending or permanent DTC or the MIL on`.
- Commit 2: `docs(T-AUD-792): progress note, result, blocker record`.

## Validation evidence
- Step 1: `NOREPRO D1` (BASE: `REPRO D1`).
- Step 2: `1 failed, 1107 passed, 5 skipped in 9.53s`. The failure is `test_t_aud_110_override_dtc_gating.py::test_c9_and_c5_overrides_honour_dtc_gating[pids1-NF-002-dtcs1-True]`. NEW module: `5 passed in 0.37s`.
- Step 3: `git status --porcelain` is empty after commit 2. While this row ran, the parallel row T-AUD-791 committed its own files (`657ef5ae`, `82836170`) on the same branch.
- Mutation: when I removed the `permanent_dtcs` trigger, `test_permanent_dtc_abstains` failed (`1 failed, 4 passed`).
- pyright `0 errors`; ruff clean; `--select S` shows only S101 in the test (the same pytest idiom as the existing tests); isolation `violations: 0`; import sanity `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `NOREPRO D1` |
| 2 | NOT MET | the NEW module has 5 passed, but the suite has 1 failure (T-AUD-110 NF-002/P0171 case), which R1 causes; see the blocker record |
| 3 | MET with note | `git diff 477a4501 --stat` lists, for this row, the 4 files in Files to touch plus `T-AUD-792.blocker.json`, which the header authorises. The other 5 paths are T-AUD-791's commits `657ef5ae` and `82836170` (`lab_pipeline_aggregator.py`, `test_t_aud_671_d6_cold_obd_no_fallback.py`, its note and its result) |

## Decisions the task did not specify
- `active_mil` is `None` when the key is absent or `None`, otherwise `bool(value)`. Only `True` blocks (hard absence).
- The R1 guard goes right after the `None` return, so the no-C9-columns path is unchanged.
- I kept the R1 implementation committed and did not edit `test_t_aud_110` (not authorised). The conflict is recorded as a soft CONTRADICTION.
- I committed the blocker record in commit 2 so that step 3 shows no lines for this row.

## Pre-existing changes preserved
The parallel row T-AUD-791's files were not staged or edited; that row committed them itself.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> ce5a7f0d` (only this row's commits; leave T-AUD-791's commits in place) on the task branch, or `git restore --source 477a4501 <path>`.

## Remaining risks or uncertainties
- Cowork must rule on the T-AUD-110 case: flip `(_C9_HEALTHY, "NF-002", ["P0171"], True)` to `False` (NF-002 can no
  longer fire through C9 when P0171 is confirmed), or narrow R1. Until then the COMLab suite has 1 failure on this
  branch, and the rows that follow (T-AUD-793..802) will see it.
- `baseline.sh` was NOT RUN (the task's Verification does not name it).
