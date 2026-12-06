# Result

## Status
completed

## Summary
Classified all 155 non-auto candidates in `C0001–C0185` (`docs/PRD_DTCLab.md` and `docs/HLD_DTCLab.md`) into `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` (`TD0001`–`TD0189`, 189 claims: 86 domain, 103 `NON_DOMAIN`), linking claims to root wiki/code/earlier-`TD` claims and flagging 7 `suspect` rows.

## Files changed
- `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` (appended `TD0001`–`TD0189`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-34.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-34.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab dtclab --set docs --first C0001 --last C0185` (baseline: `CLAIMS FAIL 155 error(s)`; final: `CLAIMS OK dtclab/docs range C0001-C0185 candidates 155 covered claims 189`)
- Out-of-range check on `dtclab_docs_claims.csv` and `git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_docs_candidates.csv labs/dtclab/docs` (`0 0`)
- `git status --porcelain`

## Validation evidence
- Step 1:
  ```text
  classes DIAGNOSTIC_THRESHOLD=6 INTERNAL_PARAMETER=80 NON_DOMAIN=103
  suspect 7
  CLAIMS OK dtclab/docs range C0001-C0185 candidates 155 covered claims 189
  ```
- Step 2: `0 0` (0 claims outside `C0001–C0185`, 0 diff lines on `dtclab_docs_candidates.csv` and `labs/dtclab/docs`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab dtclab --set docs --first C0001 --last C0185` printed `classes ...`, `suspect 7`, and P2 `CLAIMS OK dtclab/docs range C0001-C0185 candidates 155 covered claims 189` |
| 2 | MET | Out-of-range claim count = `0`, `git diff` on candidates/docs = `0` (`0 0`) |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-34.md` records step 1 lines, link counts (TW=5, other wiki=1, RK=11, TD=43, suspect=7, unlinked=23), and the 7-row suspect table |

## Decisions the task did not specify
- Linked `C0023` (`2008+`) to root `CW0105` (`≈2008+`) because `TW0208` (`2008`) points to `CW0105` per R2's root-following rule.
- Kept `C0075` (`DtcLabDnaView` `2` flags: `has_catalyst, egr_equipped`) unlinked rather than flagging against `CW0140` (`DtcLabDnaView field count = 11` for Stage-A projection), as boolean gating flag count and total projection field count are distinct quantities.
- Flagged `TD0085` (`HLD_DTCLab.md:54`, `6` flags) as `differs from TD0046 (7)` where `PRD_DTCLab.md:118` and `HLD_DTCLab.md:90` state `7` derived symptom flags.
- Flagged `TD0107` and `TD0170` (`1–15` `%` for `PENDING_FAIL_MARGINAL`) as `differs from RK0103 (<= 15)` per R2/R4 (range vs single bound).

## Pre-existing changes preserved
- None (clean worktree at start).

## Rollback
- `git restore apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-34.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-34.md`.

## Remaining risks or uncertainties
- None.
