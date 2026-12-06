# Result

## Status
completed

## Summary
Ruling T-AUD-78 is applied to the three v1 `obd_live_pids` trim gates in `labs/comlab/comlab/config/global_fault_registry.json`:
ERR-MW-003 `shrtft1` IN_RANGE `[-25.0, 10.0]`, ERR-CT-003 (CAM_TIMING_RETARDED_MAP) `longft1` LESS_THAN_OR_EQUAL `-10.0`,
ERR-CF-006 `longft1` IN_RANGE `[-10.0, 10.0]`. I added Cowork's 8-case test without changes. Before the edit it gave
4 failed, 4 passed. After the edit it gives 8 passed. The pinned suites and the corpus equal P2.

## Files changed
- `labs/comlab/comlab/config/global_fault_registry.json` (MODIFY, R2, via `git apply rehearsal.patch`)
- `labs/comlab/tests/unit/test_t_aud_79_trim_gates_g5c.py` (CREATE, copy of `C:/4DApp/recheck/T-AUD-79/`, `cmp` same)
- `apps/wired/audit_tasks/progress_notes/T-AUD-79.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-79.md` (CREATE, uncommitted)
- `C:/4DApp/recheck/T-AUD-79/after_impl.json` (RUNTIME, step 3)

## Commands executed
First action and Preconditions verbatim; `git apply --check -v` then `git apply` on `rehearsal.patch`;
red run `pytest -q tests/unit/test_t_aud_79_trim_gates_g5c.py`; `py -m ruff check` on the test; Verification steps 1-4
verbatim; `git add <2 paths>`; `git -c user.name=Claude ... commit`.

## Validation evidence
- step 1: `557 passed, 5 skipped in 2.27s`; `629 passed in 10.89s`
- step 2: `193 passed in 8.22s`; `8 passed in 0.41s`
- step 3: `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0`
- step 4: no output (grep exit 1); the unfiltered `diff` against `rehearsal.patch` exits 0
- Previous decisive failure gone: the red run (`4 failed, 4 passed`: MW-003 -15, CT-003 -20 / 6 KeyError `longft1`,
  CF-006 +15) now passes 8/8.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | steps 1-3 output above equals P2 |
| 2 | MET | step 4 prints nothing; full diff exit 0 |
| 3 | MET (with note) | commit 110a876 holds exactly the two R2 files. After the commit, `git status --porcelain` shows only the two uncommitted deliverables (the note and this RESULT; Cowork commits them). See Decisions. |

## Decisions the task did not specify
- I applied the R2 edits with `git apply` of Cowork's `rehearsal.patch` and did not hand-edit. The bytes are identical,
  the file is edited in place, and LF is kept (R3).
- Criterion 3 requires an empty porcelain after the commit, but Deliverables 2-3 write the note and the RESULT into
  tracked folders of the clone. I left them uncommitted, so Cowork can commit them on acceptance (the T-AUD-119
  practice). They are the only `??` lines.

## Pre-existing changes preserved
None existed: the baseline porcelain was empty.

## Rollback
`git -C repo reset --hard bed82e1` on `fix/T-AUD-79` only (or `git revert 110a876`).

## Remaining risks or uncertainties
- The corpus has no case that these gates change (changed 0 of 314). The new behaviour is covered only by the 8 unit
  cases.
- The duplicate v1 fault_ids (the ERR-CT-003 VVT_FAILURE entry was not touched) stay open for T-AUD-120.

## Git
`git -C repo branch --show-current` → `fix/T-AUD-79`
`git -C repo log --oneline fix/T-AUD-78..HEAD` →
```
110a876 fix(T-AUD-79): G5c v1 trim gates per ruling T-AUD-78 (MW-003 shrtft1 [-25,10], CT-003 longft1 <= -10, CF-006 longft1 [-10,10])
bed82e1 T-AUD-79 authored (G5c code gates, tier 3, rehearsed); T-AUD-120 registered (v1 duplicate fault_ids)
```
(bed82e1 is Cowork's authoring commit and was present at the baseline. 110a876 is this task's single commit.)
