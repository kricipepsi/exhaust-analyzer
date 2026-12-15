# Result

## Status
completed

## Summary
`DataFusionSanitizer.sanitize` now returns `historical_fault_context=UNKNOWN` when no code is in `$03`, `$07` or `$0A`. When a code is stored, it still classifies from the freeze frame (T-AUD-675 D4). Probe D4 prints `NOREPRO D4`. I re-pinned three existing integration tests that asserted the defect (R3, soft SCOPE finding).

Branch: `audit-T-AUD-fixes-20261211` (`git -C repo branch --show-current`)

`git -C repo log --oneline 343266c9..HEAD` (this row's commits: `faaca502`, `e57c04d7`, plus the docs commit; the others are parallel rows T-AUD-837/839/842):
```
e7bfe986 docs(T-AUD-842): progress note and RESULT
4e58f31f docs(T-AUD-837): progress note and RESULT
e57c04d7 test(T-AUD-850): R3 re-pin test_pipeline_historical_context_cold_start, _idle, _load to a stored DTC (asserted T-AUD-675 D4 defect)
62b6ba8b docs(T-AUD-839): progress note and RESULT
faaca502 fix(T-AUD-850): historical_fault_context is UNKNOWN when no DTC is stored (T-AUD-675 D4)
2852f8db fix(T-AUD-837): O2Normalizer wideband passthrough reads canonical fuel_system_status (T-AUD-674 D4)
36a21c4a fix(T-AUD-842): unit conversion runs when canonical key is None (T-AUD-674 D9)
c31578c9 fix(T-AUD-839): VEEngine abstains on non-positive displacement (T-AUD-674 D6)
```
(The commit-2 docs commit for this row comes after this listing.)

## Files changed
- `labs/dtclab/dtclab/core/data_fusion_sanitizer.py`: Step 3 is guarded on a stored DTC, else `HistoricalFaultContext.UNKNOWN`. One import added. (commit `faaca502`)
- `labs/dtclab/tests/test_t_aud_675_d4.py`: NEW, 4 tests (2 decisive, 2 guards). (commit `faaca502`)
- `labs/dtclab/tests/integration/test_dtclab_pipeline.py`: R3 re-pin of `test_pipeline_historical_context_cold_start`, `test_pipeline_historical_context_idle` and `test_pipeline_historical_context_load` (`_raw_dtcs_empty()` → `_raw_dtcs_p0420_only()`; assertions unchanged). (commit `e57c04d7`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-850.md`, `T-AUD-850.blocker.json` (soft-only, validator `OK`), this RESULT. (commit 2)

## Commands executed
See the note: First action, Preconditions, Verification 1-4 on BASE and after, the red gate, the mutant (`git show 343266c9:<file> > <file>`, then `git restore`), py_compile, ruff, ruff `--select S`, pyright, the import sanity check and the blocker validator.

## Validation evidence
- Step 1: base `REPRO D4 no DTC stored, historical_fault_context=HISTORICAL_IDLE_FAULT vs UNKNOWN ...` → after `NOREPRO D4 codes=[] ctx=UNKNOWN`.
- Step 2: base `599 passed` → after `603 passed in 7.44s` (+4 NEW; 0 failed, 0 error). The previous decisive failure (the 2 decisive NEW cases giving `HISTORICAL_IDLE_FAULT`) is gone.
- Step 3: `284 passed` base → `284 passed in 43.73s` after.
- Step 4: after this row's commits, no line for this row's files.
- Red gate on BASE: `AssertionError: assert <HistoricalFa...L_IDLE_FAULT'> == <HistoricalFa...WN: 'UNKNOWN'>`; 2 failed, 2 passed. Mutant: 2 failed (same decisive cases), 2 passed.
- ruff clean; pyright 0 errors; `from wired import diagnose` imports ok.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1-4 after-state above |
| 2 | MET | NEW decisive tests fail on BASE with `HISTORICAL_IDLE_FAULT` vs `UNKNOWN` (red gate and mutant) |
| 3 | MET | `git show --stat faaca502 e57c04d7`: only the sanitizer, the NEW test and the R3 re-pin file |

## Decisions the task did not specify
- "No code in any list" means all three validated lists are empty. A pending-only or permanent-only code still counts as stored, and a guard test pins this. Reason: the field is the context at the DTC storage moment, and a pending code is a stored DTC.
- The NEW test inlines the era3_014 freeze frame and does not read the audit trace, so the lab suite does not depend on `audit/`.
- The re-pin uses the existing helper `_raw_dtcs_p0420_only()`, so no new fixture was needed.
- I wrote the soft SCOPE finding to `T-AUD-850.blocker.json` (the header authorises it; R3 asks for the finding) and committed it with the note.

## Pre-existing changes preserved
At First action the tree was clean. Parallel rows T-AUD-837/839/842 (obdlab files and their notes) appeared on the same branch during the run. I left them alone, and they then committed their own work.

## Rollback
`git -C repo revert e57c04d7 faaca502` (and the docs commit) on the task branch.

## Remaining risks or uncertainties
- A run with a freeze frame but no stored code now reports `UNKNOWN` where it reported a classified context before. The triage row says no COMLab consumer reads the field, and the wired suite is unchanged (284 passed).
