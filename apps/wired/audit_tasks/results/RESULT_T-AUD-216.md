# Result

## Status
completed

## Summary
Ruled all 58 `RULE` rows of slice 2 (`VK0061`–`VK0121`) in `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` against the VINLab, GASLab, and sibling lab wiki registers and `wiki_claims_closing.csv`. Verdict counts for the 58 slice rows: 32 `CODE_ONLY`, 18 `MATCH`, 7 `INTERNAL`, 1 `MISMATCH` (`VK0090` vs `CW0163`).

## Files changed
- `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` (MODIFIED: 58 P2 `RULE` rows `VK0061`–`VK0121` ruled)
- `apps/wired/audit_tasks/progress_notes/T-AUD-216.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-216.md` (CREATED)

## Commands executed
- `C:\4DApp\.venv\Scripts\python.exe -I crosscheck.py check --code claims_vinlab.csv --wiki ... --sheet crosscheck_vinlab.csv`
- `git diff -U0 fix/T-AUD-44 -- crosscheck_vinlab.csv`
- `git status --porcelain`

## Validation evidence
- Step 1 (`crosscheck.py check`): `0` `verdict 'RULE'` errors, `0` other `ERROR`s, `CROSSCHECK OK crosscheck_vinlab.csv rows 118`.
- Step 2 (`git diff -U0 fix/T-AUD-44 -- crosscheck_vinlab.csv`): `0` non-`RULE` rows changed, `58` rows changed, first `VK0061`, last `VK0121`.
- `git status --porcelain`: lists only `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-216.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-216.md`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `0`, `0`, `CROSSCHECK OK crosscheck_vinlab.csv rows 118` |
| 2 | MET | Step 2 printed `0`, `58`, `VK0061`, `VK0121` |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-216.md` includes the 58-row rulings table and verdict counts |

## Decisions the task did not specify
- `VK0079` and `VK0084` (`3750` rpm dataclass default and fallback when `noise_rpm` and `rated_rpm` are unavailable/out of bounds) were ruled `INTERNAL` rather than `MATCH` to `CW0422` (`~3750` rpm under `ECE R51 / ISO 5130`), because `CW0422` matches the UNECE R51 mid-rated-RPM branch (`VK0088`) whereas `VK0079`/`VK0084` are internal fallback defaults.

## Pre-existing changes preserved
- None (`git status --porcelain` was clean at baseline; all slice 1 rows from `fix/T-AUD-44` were preserved byte-for-byte).

## Rollback
- `git restore apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` and remove the two untracked files (`progress_notes/T-AUD-216.md`, `results/RESULT_T-AUD-216.md`).

## Remaining risks or uncertainties
- None.
