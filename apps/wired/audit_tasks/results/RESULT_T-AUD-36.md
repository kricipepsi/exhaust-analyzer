# Result

## Status
completed

## Summary
Ruled all 26 `RULE` rows (`RK0001`–`RK0034`, slice 1 of 4) in `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` against the OBDLab, GASLab, and sibling lab wiki registers and `wiki_claims_closing.csv`. Verdict counts: `MATCH`: 19, `CODE_ONLY`: 5, `MISMATCH`: 1 (`RK0014`), `INTERNAL`: 1 (`RK0029`).

## Files changed
- `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` (modified 26 `RULE` rows `RK0001`–`RK0034` only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-36.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-36.md` (created)

## Commands executed
- First action baseline check (`git branch --show-current`, `git status --porcelain`, slice `RULE` count = `26`)
- Preconditions check (`checked`, no `MISSING` line) and baseline `crosscheck.py check` (`103` `verdict 'RULE'`, `0` other errors)
- Python register search across OW, W, CW, TW, NW, SW, VW and `C:/4DApp/external_research/wiki_claims_closing.csv`
- Python `csv.DictWriter` update of `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv`
- Verification step 1 (`crosscheck.py check`) and step 2 (`git diff -U0 1b62377 -- crosscheck_obdlab.csv`)

## Validation evidence
- Step 1 (`crosscheck.py check`): `77` remaining `verdict 'RULE'` rows, `0` other `ERROR` lines.
- Step 2 (`git diff -U0 1b62377 -- crosscheck_obdlab.csv`): `0` non-RULE rows changed, `26` rows changed, first row `RK0001`, last row `RK0034`.

## Criteria
1. Criterion 1 (Step 1 prints P4 count `77`, then `0`): `MET` — printed `77` then `0`.
2. Criterion 2 (Step 2 prints `0`, P2 count `26`, `RK0001`, `RK0034`): `MET` — printed `0`, `26`, `RK0001`, `RK0034`.
3. Criterion 3 (Note discloses table of P2 rulings and verdict counts): `MET` — recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-36.md`.

## Decisions the task did not specify
- For `RK0014` (`0.50` V upper bound of `STOICHIOMETRIC_CENTER`), selected `OW0140` (`0.51 – 0.59` V, `STOICH_RICH_SIDE`, mapped lambda `1.00`) as `wiki_claim` to capture the §11.1 discrepancy that `0.51–0.59` V belongs to stoichiometric rather than `RICH_STATE`.
- For `RK0031` and `RK0032` (`_TRIM_MIN = -100.0` and `_TRIM_MAX = 99.22` in `semantic_consistency_checker.py`), selected `OW0038` (`Physics_Gate_4 trim lower bound`, `< −100` %) and `OW0039` (`Physics_Gate_4 trim upper bound`, `> 99.22` %) as the exact root claims for `semantic_consistency_checker.py`.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at baseline).

## Rollback
`git checkout -- apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-36.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-36.md`.

## Remaining risks or uncertainties
None for slice 1 (`RK0001`–`RK0034`). The remaining 77 `RULE` rows belong to slices 2–4 (T-AUD-56, 57, 58).
