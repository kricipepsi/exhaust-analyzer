# Result

## Status
completed

## Summary
Appended 187 claim rows (`VD0095`–`VD0281`) to `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` covering all 137 non-auto candidates in `C0103-C0289` (`docs/HLD_VINLab.md` and `docs/LLD_VINLab.md`), linked domain claims to root wiki/earlier-VD claims, and flagged 2 `suspect` rows (`VD0148`, `VD0211`) where low-volume WMI relocated positions `12–14` / `12-14` differ from `VD0016` (`12–13`).

## Files changed
- `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` (appended `VD0095`–`VD0281`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-206.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-206.md` (created)

## Commands executed
- `C:\4DApp\.venv\Scripts\python.exe -I apps\wired\audit_tasks\labaudit\register.py check --lab vinlab --set docs --first C0001 --last C0102`
- `C:\4DApp\.venv\Scripts\python.exe -I apps\wired\audit_tasks\labaudit\register.py check --lab vinlab --set docs --first C0103 --last C0289`
- Out-of-range check and `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs`
- `git status --porcelain`

## Validation evidence
- Step 1:
  - `classes INTERNAL_PARAMETER=118 LEGAL_LIMIT=64 NON_DOMAIN=96 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=1`
  - `suspect 3`
  - `CLAIMS OK vinlab/docs range C0103-C0289 candidates 137 covered claims 281`
- Step 2: `0 0`

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab vinlab --set docs --first C0103 --last C0289` printed `classes ...`, `suspect 3`, `CLAIMS OK vinlab/docs range C0103-C0289 candidates 137 covered claims 281` |
| 2 | MET | Out-of-range count `0` and `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs` line count `0` (`0 0`) |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-206.md` discloses step 1 lines, link counts (`VW`=52, other wiki=16, code=0, earlier `VD`=31, `suspect`=2, unlinked=44), and suspect table (`VD0148`, `VD0211`) |

## Decisions the task did not specify
- For `C0274`–`C0277` (`disp <= 1.2`, `<= 2.5`, `<= 3.5`, `<= 5.0`), only the upper bound appears in the line text (`0`, `1.2`, `2.5`, `3.5` lower bounds are on preceding `elif` lines), so `value` was recorded as `<= 1.2`, `<= 2.5`, `<= 3.5`, `<= 5.0` with `same_as` and `suspect` empty rather than linking to the `VW0161`–`VW0167` two-sided range claims.

## Pre-existing changes preserved
- None (starting `git status --porcelain` was empty).

## Rollback
`git restore apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-206.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-206.md`.

## Remaining risks or uncertainties
- None.
