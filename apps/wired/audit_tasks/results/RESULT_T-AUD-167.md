# Result

## Status
partial

All R1, R3, R4 and R5 deletions are done. In R2, 29 of the 30 constants are deleted. `MIN_CONFIDENCE_THRESHOLD` is
kept on purpose because of a soft CONTRADICTION finding, recorded in
`apps/wired/audit_tasks/progress_notes/T-AUD-167.blocker.json`. That is the first and only item not deleted.

## Summary
`FaultAtlasRouter` no longer has the 11 dead v1 arguments, their `self._enable_*` attributes, `_ecu_hw_checker`, 29
dead module constants with their comments, or the five orphan banners. `LabPipelineAggregator` no longer has
`enable_delta`. The two imports that became unused (`ECUHardwareChecker`, `VEValidity`) are also gone. The diff has
deletions only: 112 lines, no insertions. The suites (P2) and the v7 corpus (P3) did not change.

`MIN_CONFIDENCE_THRESHOLD` remains because `labs/comlab/tests/unit/test_router_spans.py:62` calls
`monkeypatch.setattr(router_mod, "MIN_CONFIDENCE_THRESHOLD", 0.0)`. That call uses raising=True, so deleting the
constant makes the `_threshold_relaxed` fixture raise `AttributeError`, and P2 breaks. The test file is outside
`### Files to touch ###`, and R4 says "Change no test". To finish, authorise that file, delete the fixture line (or the
fixture and its use in `in_memory_exporter`), then delete lines 52-57 of the router (the comment block and the
constant).

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py`: 105 lines deleted
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py`: 2 lines deleted
- `labs/comlab/tests/unit/test_fault_atlas_router.py`: 5 lines deleted (the `_resolve_pid` banner and 2 blank lines)
- `apps/wired/audit_tasks/progress_notes/T-AUD-167.md` and `.blocker.json`: new, not committed
- `apps/wired/audit_tasks/results/RESULT_T-AUD-167.md`: new, not committed
- `C:/4DApp/recheck/T-AUD-167/after.json`: written at run time by step 4

## Commands executed
- First action, Preconditions, Verification steps 1 and 2 (baseline), all as written in the task.
- `rg` over `*.py` for every R1-R3 name, outside `audit/scratch` and `Vault`.
- Settling one-liner: `del m.MIN_CONFIDENCE_THRESHOLD` then `pytest.MonkeyPatch().setattr(...)` raised `AttributeError`.
- `sed -i` line deletions, then `ruff check` (R4), then Verification steps 1-6 as written.
- `git add <3 paths>`, then `git -c user.name=Claude ... commit`.

## Validation evidence
- Step 1: before, `LEFT 43` (= P1). After, `left const MIN_CONFIDENCE_THRESHOLD` / `LEFT 1`.
- Step 2: `466 passed in 8.95s` / `193 passed in 8.20s` / `79 passed in 5.20s` (= P2; no failed, error or skipped).
- Step 3: `All checks passed!`
- Step 4: `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0`
- Step 5: `0`
- Step 6: no output.
- `git status --porcelain`: only the note, the `.blocker.json` and this RESULT (all untracked).

```
$ git -C repo branch --show-current
fix/T-AUD-167
$ git -C repo log --oneline 421f6060..HEAD
83ed7f3e refactor(T-AUD-167): retire dead v1 router flags, constants and banners
```

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | NOT MET | step 1 prints `LEFT 1` (only `MIN_CONFIDENCE_THRESHOLD`, kept per the soft finding); before `LEFT 43` |
| 2 | MET | step 2: 466 / 193 / 79 passed |
| 3 | MET | step 3: `All checks passed!` |
| 4 | MET | step 4: P3 lines and `gained 0 lost 0` |
| 5 | MET | step 5: `0` |
| 6 | MET | step 6: no output |

## Decisions the task did not specify
1. On the R2/P2 contradiction, I kept `MIN_CONFIDENCE_THRESHOLD`. I did not edit an unauthorised test, because the
   write-scope invariant is standing. The other option would break P2. Cowork can correct this from the record.
2. Comments that sit below a constant (the file's main style in that block) belong to that constant. They are deleted
   with it. R2 names only comments "directly above".
3. For the PID resolver banner, I deleted 6 lines (frame, title, frame, blank, 2 comment lines). The dash line after
   them is the top frame of `# FaultAtlasRouter` and stays.
4. For the test banner, I also deleted the 2 blank lines after it, so 2 blank lines still separate the two functions.
5. `VEValidity` was the only name in a parenthesised import, so I deleted all 3 lines of that import statement.
6. The test-file edit is in the same commit as the router and aggregator, as one commit.

## Pre-existing changes preserved
At the start, the tree was clean (`git status --porcelain` printed nothing). There was nothing to preserve.

## Rollback
`git -C repo reset --hard 421f6060` on `fix/T-AUD-167` (task branch only), or `git revert 83ed7f3e`.

## Remaining risks or uncertainties
- The `MIN_CONFIDENCE_THRESHOLD` follow-up is owed (see Summary).
- Pyright gave no verdict (it is not a task gate). The repo `pyrightconfig.json` `venvPath` warnings hid the summary.
- `Vault/` and `audit/scratch/` still name deleted items. They are out of scope by the task's terms.
- `## Time` has one phase end recorded as ABSENT: the session paused before a clock read.
