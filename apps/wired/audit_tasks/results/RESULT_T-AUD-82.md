# Result

## Status
completed

## Summary
Authored `apps/wired/audit_tasks/codeaudit/sourcing/G7.csv` for G7 pairs `P037`, `P038`, and `P044` using the fetched sources in `C:/4DApp/recheck/.firecrawl/aud82` (`q2.json`: MOTOR and OnAllCylinders), converting vacuum in inHg to MAP in kPa at sea level (`101.3 - 3.386 * inHg`). Verdicts: `P037` = `CODE`, `P038` = `BOTH`, `P044` = `CODE`.

## Files changed
- `apps/wired/audit_tasks/codeaudit/sourcing/G7.csv` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-82.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-82.md` (created)

## Commands executed
- First action & preconditions check (`git branch --show-current`, `git status --porcelain`, file existence checks)
- Python extraction of `P037`, `P038`, `P044` from `apps/wired/audit_tasks/codeaudit/mismatch_triage.csv`
- Python CSV creation of `apps/wired/audit_tasks/codeaudit/sourcing/G7.csv`
- Verification step 1: `C:/4DApp/.venv/Scripts/python.exe -I sourcing_check.py --sheet sourcing/G7.csv --pairs P037 P038 P044 --sources C:/4DApp/recheck/.firecrawl/aud82`
- Verification step 2: `git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` and `git status --porcelain`

## Validation evidence
- Step 1 output:
  `{'CODE': 2, 'BOTH': 1}`
  `SOURCING OK sourcing/G7.csv rows 3`
- Step 2 output:
  `0` (no changes to `mismatch_triage.csv` or `labs/`)
  `git status --porcelain` lists only the three deliverable files.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `sourcing_check.py` printed `{'CODE': 2, 'BOTH': 1}` then `SOURCING OK sourcing/G7.csv rows 3` (P1) with exit code 0. |
| 2 | MET | `git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` count is `0`. |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-82.md` contains the 3-row summary table and one-sentence per-pair verdict justifications. |

## Decisions the task did not specify
- For `P037` (worn engine / low compression), no fetched source gives a numeric inHg range for worn rings alone; per R4, MOTOR's direction-only statement ("lower than normal" vacuum vs normal 18-22 in.-Hg = 27-40 kPa) was used to assign `CODE` with `sourced_value` `> 40 (low vacuum)`.
- For `P038` (incorrect valve timing), OnAllCylinders states 8-14 inHg (54-74 kPa), which excludes both code (`< 30.0` kPa) and wiki (`45` kPa ≈ 16.6 inHg), so verdict `BOTH` was assigned.

## Pre-existing changes preserved
- Working tree was clean at start; no pre-existing changes existed.

## Rollback
- Delete the three untracked files (`G7.csv`, `T-AUD-82.md`, `RESULT_T-AUD-82.md`).

## Remaining risks or uncertainties
- `P037` relies on a direction-only statement because no fetched source gives a numeric inHg range for worn piston rings alone.
