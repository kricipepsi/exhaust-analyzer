# Result

## Status
completed

## Summary
Replaced the numeric-first BMW branch in `_infer_bmw` (`labs/vinlab/vinlab/overlay/cylinder_heuristic.py`) so cylinder count is read from digits 3-4 (`"12"` -> V12, checked first) and digit 3 (`"4"` -> I4, `"6"` -> I6, `"8"` -> V8), falling back to `_make_disp_hint_with_induction`, with R2 comment/docstring updates and three R3 tests in `labs/vinlab/tests/unit/test_cylinder_heuristic.py`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-08T09:30:39Z | 2026-12-08T09:32:01Z | 1.4 | ABSENT |

## Files changed
- `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` (modified: R1 rule, R2 comment and docstring)
- `labs/vinlab/tests/unit/test_cylinder_heuristic.py` (modified: R3, 3 tests added)
- `apps/wired/audit_tasks/progress_notes/T-AUD-214.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-214.md` (created)

## Commands executed
- `/tmp/T-AUD-214_step1.sh`: First action (`git branch --show-current`, `git status --porcelain`, `grep -c`), preconditions, and baseline VINLab `pytest` (P1).
- `/tmp/T-AUD-214_step2.sh`: Red gate on `tests/unit/test_cylinder_heuristic.py` after adding R3 tests.
- `/tmp/T-AUD-214_step3.sh`: Mutant check on `test_bmw_numeric_codes_match_tecdoc_extract` with `code[2:4] == "12"` removed.
- `/tmp/T-AUD-214_step4.sh`: Final `### Verification ###` steps 1-3 and `git status --porcelain`.

## Validation evidence
- Baseline P1 (before edits): `407 passed, 8 skipped in 10.42s`
- Red gate (R3 tests before R1/R2 edit): `3 failed, 48 passed in 0.60s` (`234EA` got 6 != 4, `206S4` got 4 != 6, TecDoc extract had 16 mismatches out of 54)
- Mutant check (`code[2:4] == "12"` removed): `1 failed, 50 deselected in 0.41s` (`AssertionError: Mismatched BMW numeric codes: 5012A (expected 12, got 8)`)
- Verification step 1 (P2): `51 passed in 0.39s`
- Verification step 2 (P3): `410 passed, 8 skipped in 10.48s`
- Verification step 3: `All checks passed!`

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed `51 passed in 0.39s` (P2: `51 passed`) |
| 2 | MET | Step 2 printed `410 passed, 8 skipped in 10.48s` (P3: `410 passed, 8 skipped`; P1 before: `407 passed, 8 skipped in 10.42s`) |
| 3 | MET | Step 3 printed `All checks passed!` |
| 4 | MET | Mutant check with `code[2:4] == "12"` removed failed `test_bmw_numeric_codes_match_tecdoc_extract` with `AssertionError: Mismatched BMW numeric codes: 5012A (expected 12, got 8)` (`1 failed, 50 deselected in 0.41s`), then restored; recorded in `T-AUD-214.md` |

## Decisions the task did not specify
- Preserved the existing `len(code) >= 3 and code[1].isdigit() and code[2].isdigit()` guard on the numeric-first branch in `_infer_bmw`.
- No git commit was made in the `agy/T-AUD-214` worktree per `T-AUD-214.go.txt` lane rule (Cowork commits on `fix/T-AUD-214` when promoting).

## Pre-existing changes preserved
- None (starting `git status --porcelain` was clean).

## Rollback
- `git restore labs/vinlab/vinlab/overlay/cylinder_heuristic.py labs/vinlab/tests/unit/test_cylinder_heuristic.py` and remove the untracked note/result files.

## Remaining risks or uncertainties
- None.
