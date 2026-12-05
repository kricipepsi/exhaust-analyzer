# Result

## Status
completed

## Summary
Created the DTCLab wiki claim register `apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv` (`TW0001`–`TW0685`) covering all 581 non-auto candidates across the 13 `labs/dtclab/wiki/*.md` files, linked matching claims to GASLab (`W*`, using `wiki_claims_closing.csv` where applicable), COMLab (`CW*`), and earlier `TW*` claims, and flagged 10 `suspect` rows (including 2 repeat references) where values differ from GASLab.

## Files changed
- `apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv` (created, 685 claim rows)
- `apps/wired/audit_tasks/progress_notes/T-AUD-32.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-32.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab dtclab --set wiki`
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_wiki_candidates.csv labs/dtclab/wiki`
- `git status --porcelain`

## Validation evidence
- Step 1:
  ```text
  classes DIAGNOSTIC_THRESHOLD=121 INTERNAL_PARAMETER=104 LEGAL_LIMIT=22 NON_DOMAIN=373 PHYSICAL_CONSTANT=10 RULE_OF_THUMB=9 TYPICAL_RANGE=46
  suspect 10
  CLAIMS OK dtclab/wiki candidates 581 covered claims 685
  ```
- Step 2: `0` changed files in `dtclab_wiki_candidates.csv` and `labs/dtclab/wiki`; `git status --porcelain` shows only the 3 deliverable files.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab dtclab --set wiki` printed `classes ...`, `suspect 10`, and `CLAIMS OK dtclab/wiki candidates 581 covered claims 685` with exit 0. |
| 2 | MET | `git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_wiki_candidates.csv labs/dtclab/wiki` returned `0` lines. |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-32.md` discloses step 1 output, link counts (`W`: 39, `CW`: 8, `TW`: 80, `suspect`: 10, unlinked domain: 185, `NON_DOMAIN`: 373), and the 10-row suspect table. |

## Decisions the task did not specify
-none

## Pre-existing changes preserved
- None (clean worktree at start).

## Rollback
- Remove the 3 newly created untracked files (`dtclab_wiki_claims.csv`, `T-AUD-32.md`, `RESULT_T-AUD-32.md`).

## Remaining risks or uncertainties
- None.
