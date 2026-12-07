# Result

## Status
completed

## Summary
Slice 5 of the v1 test retirement. Of the 31 tests in `## T-AUD-154` of `codeaudit/v1_test_slices.md`, all in
`labs/comlab/tests/unit/test_fault_atlas_router.py`: 23 V1_ONLY tests deleted (R1); 8 SHARED tests converted to v2
(R2/R2a), of which 7 pass and are KEPT and 1 (`test_route_returns_orchestrator_output`) fails on v2 and is
DELETED-ON-V2. The 3 helpers and 3 imports used only by the deleted tests are removed (R3). Step 1 prints
`SLICE OK T-AUD-154 deleted 24 kept 7`, step 2 prints `0`, and the COMLab suite is `543 passed`.

One soft contradiction (A1, `progress_notes/T-AUD-154.blocker.json`, validator `OK`): the 3 SHARED
`test_catalyst_override_*` tests passed after a fixture-only swap to `router_v2`, but they still called
`execute_triage_loop`, which the checker counts as v1. I passed `None` as the unused verdict, as the production v2
call does (`fault_atlas_router.py:2205-2206`), so they stay KEPT with no assert change. The fallback is to delete
them (D 27, K 4).

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-154
$ git -C C:/4DApp/repo log --oneline c650fdc6..HEAD
5214cede test(T-AUD-154): retire v1 router tests 32-62 of test_fault_atlas_router.py (deleted 24, kept 7 on v2)
```
Base `c650fdc6` = "Ledger: T-AUD-153 accepted (99)", the tip at the start.

## Files changed
- `repo/labs/comlab/tests/unit/test_fault_atlas_router.py` (MODIFY, 18+/767−, commit `5214cede`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-154.md` (CREATE, untracked)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-154.blocker.json` (CREATE, untracked; authorised by the header)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-154.md` (CREATE, untracked)

## Commands executed
- First action: branch `fix/T-AUD-154`, porcelain empty, `571 passed in 10.33s` (S = 571). Preconditions: `checked`.
- Step 1 before edits: `SLICE FAIL T-AUD-154 31 error(s)` (= P1).
- `pytest -q tests/unit/test_fault_atlas_router.py -k 'perception_axis or catalyst_override or test_route_'` after
  the fixture-only conversion: `1 failed, 7 passed` (`test_route_returns_orchestrator_output`).
- `py -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on the file.
- `pytest --collect-only` ID diff before/after (28 IDs removed, all in this slice).
- The task's Verification block (steps 1-3 and `git status --porcelain`).
- `validate_blocker_record.py` on the blocker record: `OK`.

## Validation evidence
```
# 1.
SLICE OK T-AUD-154 deleted 24 kept 7
# 2.
0
# 3.
543 passed in 9.46s
?? apps/wired/audit_tasks/progress_notes/T-AUD-154.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-154.md
```
The previous decisive failure is gone: `SLICE FAIL T-AUD-154 31 error(s)` → `SLICE OK`; ERROR lines 31 → 0.
Lint: ruff `All checks passed!`; ruff S 173 × S101 only (264 × S101 on base); pyright 6 errors, the same 6 as on base
`c650fdc6`, measured in place, none in changed lines.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 last line `SLICE OK T-AUD-154 deleted 24 kept 7`; 24 + 7 = 31; no `ERROR` line |
| 2 | MET | step 2 prints `0` |
| 3 | MET | step 3 `543 passed in 9.46s`, no failed/error/skipped; S − N = 571 − 543 = 28 ≥ D = 24 (the 4 extra are parametrize IDs, note A3) |
| 4 | MET | note `## Decisions — the 31 tests`: 31 rows with name, class, decision, and the failure line for the one DELETED-ON-V2 |

## Decisions the task did not specify
- A1: verdict `None` in the 3 catalyst-override tests (see Summary and the blocker JSON). Reason: keeps the only
  COMLab coverage of a rule that is live on v2, and the step-1 checker forbids `execute_triage_loop` in a kept body.
- A4: deleted the `# execute_triage_loop — §4.2 step 5` section header with its tests; kept the
  `_merge_differential_siblings` header because a later-slice test still sits under it.
- `aggregator_module` and `LabPipelineAggregator` imports kept: the converted perception test still uses them.

## Pre-existing changes preserved
none: the tree was clean at the start (`git status --porcelain` empty).

## Rollback
`git -C C:/4DApp/repo reset --hard c650fdc6` on `fix/T-AUD-154` only (or `git revert 5214cede`); delete the 3 untracked
files. To take the A1 fallback instead: delete the 3 `test_catalyst_override_*` tests from the file.

## Remaining risks or uncertainties
- A1 goes beyond R2's literal conversion (it changes a non-assert argument). Cowork rules on it.
- `test_route_returns_orchestrator_output` showed that v2 abstains (`abstain_reason='no_rule'`) for the
  IGNITION_MISFIRE + P0302 + STFT 18 % fixture that v1 routed to ERR-E2-I104. I recorded this and did not
  investigate it (out of scope).
- The pyright errors (6 × `maf_status`/`map_status`) are pre-existing and outside the slice.
