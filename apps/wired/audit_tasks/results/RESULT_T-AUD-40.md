# Result

## Status
completed

## Summary
Created `apps/wired/audit_tasks/labaudit/symptomlab_wiki_claims.csv` covering all 112 non-auto candidates in `symptomlab_wiki_candidates.csv` (`SW0001`–`SW0120`: 28 `INTERNAL_PARAMETER` claims and 92 `NON_DOMAIN` rows). Cross-referenced all domain claims against GASLab (`W`), COMLab (`CW`), DTCLab (`TW`), OBDLab (`OW`), `wiki_claims_closing.csv`, and earlier `SW` claims: 1 linked to `W0001`, 23 linked to earlier `SW` claims, 4 unlinked root claims, and 0 `suspect` rows.

## Files changed
- `apps/wired/audit_tasks/labaudit/symptomlab_wiki_claims.csv` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-40.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-40.md` (CREATED)

## Commands executed
- First action & preconditions check (`git branch --show-current`, `git status --porcelain`, file existence checks)
- Search of `labs/gaslab/audit_tasks/wikiaudit/claims.csv`, `comlab_wiki_claims.csv`, `dtclab_wiki_claims.csv`, `obdlab_wiki_claims.csv`
- Generation of `apps/wired/audit_tasks/labaudit/symptomlab_wiki_claims.csv` via `C:/4DApp/.venv/Scripts/python.exe` `csv` module
- `C:/4DApp/.venv/Scripts/python.exe -I register.py check --lab symptomlab --set wiki`
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/symptomlab_wiki_candidates.csv labs/symptomlab/wiki | Measure-Object -Line`
- `git status --porcelain`

## Validation evidence
- Step 1:
  ```
  classes INTERNAL_PARAMETER=28 NON_DOMAIN=92
  suspect 0
  CLAIMS OK symptomlab/wiki candidates 112 covered claims 120
  ```
- Step 2: `0` changed lines in `symptomlab_wiki_candidates.csv` and `labs/symptomlab/wiki`; `git status --porcelain` lists only the three created files.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab symptomlab --set wiki` printed `classes INTERNAL_PARAMETER=28 NON_DOMAIN=92`, `suspect 0`, and `CLAIMS OK symptomlab/wiki candidates 112 covered claims 120` with no `ERROR` lines. |
| 2 | MET | `git diff --name-only -- apps/wired/audit_tasks/labaudit/symptomlab_wiki_candidates.csv labs/symptomlab/wiki` count is `0`. |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-40.md` discloses step 1 lines, link counts (`W`: 1, `CW`: 0, `TW`: 0, `OW`: 0, `SW`: 23, `suspect`: 0, unlinked: 4), and the suspect table (none). |

## Decisions the task did not specify
- Classified `C0096` (`wiki/02_environmental_axes.md:120`, `Vacuum ∝ 1 / (throttle valve opening)`) as `NON_DOMAIN` because `1` is the numerator of an inverse proportionality formula rather than a domain measurement.
- Kept `Euro 1 – Euro 5` in `condition` for `C0095` (`1990–2010`, linked to `W0001`), matching `CW0001` and `TW0005`.

## Pre-existing changes preserved
none (`git status --porcelain` was clean at start).

## Rollback
Remove the three untracked files:
- `apps/wired/audit_tasks/labaudit/symptomlab_wiki_claims.csv`
- `apps/wired/audit_tasks/progress_notes/T-AUD-40.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-40.md`

## Remaining risks or uncertainties
none
