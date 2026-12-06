# Result

## Status
completed

## Summary
Appended slice 3 (`C0427-C0572`, `docs/BDD_DTCLab.md` and `docs/ADR_DTCLab.md`) as rows `TD0395..TD0513` (119 rows: 24 domain, 95 `NON_DOMAIN`) to `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv`, linking each domain claim to `TW`, `RK`, and earlier `TD` claims per R1-R5.

## Files changed
- `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` (appended `TD0395..TD0513`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-144.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-144.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I register.py check --lab dtclab --set docs --first C0427 --last C0572` (baseline: exit 1, 115 uncovered; post-edit: exit 0, `CLAIMS OK`)
- Verification step 2 check (`0 0`) and `git status --porcelain`

## Validation evidence
Step 1:
```
classes ANALYSER_SPEC=6 DIAGNOSTIC_THRESHOLD=49 INTERNAL_PARAMETER=168 NON_DOMAIN=288 PHYSICAL_CONSTANT=2
suspect 16
CLAIMS OK dtclab/docs range C0427-C0572 candidates 115 covered claims 513
```
Step 2: `0 0`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `classes ...`, `suspect 16`, and `CLAIMS OK dtclab/docs range C0427-C0572 candidates 115 covered claims 513` (no `ERROR`). |
| 2 | MET | Step 2 printed `0 0`; `dtclab_docs_candidates.csv` and `labs/dtclab/docs/` are unchanged. |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-144.md` discloses step 1 lines, link counts, and the suspect table (`TD0501`). |

## Decisions the task did not specify
- Scenario Outline / Gherkin illustrative test inputs (e.g., `71`, `1400`, `59`, `31`, `-11`, `150`, `50`, `90`, `900`, `20`, `2500`, `-3.0`, `8.0`, `16.0`, `1.0` candidate weight) were classified as `NON_DOMAIN`, while actual boundary/threshold/parameter assertions (`12` mandatory PIDs, `0` rpm soak check, `0` km/h cranking speed, `60` °C cold-start boundary, `0.0` % critical fail boundary, `15.0` % marginal boundary, `1.0`/`0.5`/`0.7` scoring/DNA weights, `[0, 1]` clamp range) were classified as domain claims and linked to `TW`/`RK`/`TD`.

## Pre-existing changes preserved
none (working tree was clean at start)

## Rollback
`git restore apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-144.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-144.md`.

## Remaining risks or uncertainties
none
