# Result

## Status
completed

## Summary
The v1 `map_kpa` gates of ERR-MW-005 (INCOMPLETE_COMBUSTION) and ERR-CT-001 (CAM_TIMING_RETARDED_MAP) in `labs/comlab/comlab/config/global_fault_registry.json` now read `GREATER_THAN 40.0` (were `LESS_THAN 30.0`), per ruling R1. The cam-timing fixture `p0016_cam_timing_retard` now reads MAP 60 kPa, the e2e docstring follows, and Cowork's 4-case test `test_t_aud_83_map_gates_g7.py` is added unchanged. Everything is in one commit, `52696a1`, on `fix/T-AUD-83`.

## Files changed
- `repo/labs/comlab/comlab/config/global_fault_registry.json` (2 rows, in place)
- `repo/labs/comlab/tests/fixtures/mock_dtc_lab.py` (docstring, `_ff(map_kpa=60.0)`)
- `repo/labs/comlab/tests/e2e/test_diagnostic_engine.py` (docstring)
- `repo/labs/comlab/tests/unit/test_t_aud_83_map_gates_g7.py` (new, copy of Cowork's file)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-83.md`, this RESULT (untracked)
- `C:/4DApp/recheck/T-AUD-83/after_impl.json` (runtime output of step 3)

## Commands executed
- First action and Preconditions as written: `fix/T-AUD-83`, empty porcelain, `rehearsal`, `checked`, with no `MISSING` line.
- `cp C:/4DApp/recheck/T-AUD-83/test_t_aud_83_map_gates_g7.py labs/comlab/tests/unit/`, then the red run (`3 failed, 1 passed`).
- `git apply --check` then `git apply C:/4DApp/recheck/T-AUD-83/rehearsal.patch`.
- Verification steps 1-4 exactly as written; `py -m ruff check` on the three .py files.
- `git add <4 paths>`; `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "fix(T-AUD-83): ..."`.

## Validation evidence
- Red, before the edit: `3 failed, 1 passed in 0.47s` (= P1).
- Step 1: `557 passed, 5 skipped in 2.26s`; `633 passed in 10.95s`.
- Step 2: `193 passed in 8.35s`; `4 passed in 0.39s`. The earlier decisive failure (`3 failed`) is gone.
- Step 3: `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0`.
- Step 4: no output (grep exit 1).
- ruff: `All checks passed!`. pyright: NOT RUN (the task has no pyright gate).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print P2 exactly (see above) |
| 2 | MET | Step 4 prints nothing |
| 3 | MET (with assumption) | `52696a1` holds the four R2 files. After the commit, `git status --porcelain` shows only the untracked progress note and this RESULT (Deliverables 2-3). See Decisions. |

## Decisions the task did not specify
- I applied R2 with `git apply` of `rehearsal.patch`, which keeps the JSON layout and line ends (R3), and did not hand-edit. Step 4 confirms the diff is identical.
- I left the progress note and RESULT uncommitted. Earlier rows show Cowork commits them at acceptance (`960af0b`, `dcd951e`). Because of that, porcelain is not literally empty after the commit: it lists only those deliverables.

## Pre-existing changes preserved
None existed: porcelain was empty at the First action.

## Rollback
`git -C C:/4DApp/repo reset --hard 59a54c4` on `fix/T-AUD-83` (task branch only), or `git revert 52696a1`.

## Remaining risks or uncertainties
- ERR-SF-004 MAP text and the OBDLab wiki valve-timing MAP are still out of scope (row T-AUD-122). The v2 rules in `labs/comlab/registry/rules/` are untouched.
- Not pushed; Cowork pushes.

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-83
$ git -C repo log --oneline fix/T-AUD-82..HEAD
52696a1 fix(T-AUD-83): G7 v1 map_kpa gates of ERR-MW-005/ERR-CT-001 to > 40 kPa; cam-timing fixture MAP 60 kPa
59a54c4 T-AUD-83 authored (G7 MAP gates, tier 3, rehearsed); T-AUD-122 registered
```
