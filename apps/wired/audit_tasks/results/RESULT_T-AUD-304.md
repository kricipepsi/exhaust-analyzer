# Result

## Status
completed

## Summary
Ruled all 23 claims in slice T-AUD-304 against the local documents cited in `EVIDENCE_T-AUD-304.md` per R1–R6, producing `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-304.csv` with `CONFIRMED=0`, `PARTLY=19`, `CONTRADICTED=0`, and `OPEN=4`.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-304.csv` (created by `ruling.py build T-AUD-304`, then populated via Python `csv`)
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-304.md` (created by `ruling.py build T-AUD-304`, unedited)
- `apps/wired/audit_tasks/progress_notes/T-AUD-304.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-304.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py build T-AUD-304`
- Python `csv` update of `RULING_T-AUD-304.csv`
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py check T-AUD-304`
- `git status --porcelain`

## Validation evidence
- `ruling.py check T-AUD-304`: `OK T-AUD-304: 23 claims, CONFIRMED=0 PARTLY=19 CONTRADICTED=0 OPEN=4` (exit 0).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `ruling.py check T-AUD-304` printed `OK T-AUD-304: 23 claims, CONFIRMED=0 PARTLY=19 CONTRADICTED=0 OPEN=4` and exited 0. |
| 2 | MET | Each verdict follows R2–R3 and each note names the source's condition; `ruling.py check T-AUD-304` verified quotes, tiers, and field lengths. |
| 3 | MET | `git status --porcelain` lists only the four paths in `### Files to touch ###`. |

## Decisions the task did not specify
- For claims with multiple `PARTLY` candidates in the same tier (e.g. W0888, W0889, W0892 with L0579 and L0526 both tier B petrol; W0891 with L0526 and L0717 both tier B petrol), selected the cited document whose operating condition or verbatim line best matched the claim (L0579 for 2500 min-1 / idle speed; L0526 line 2972 for Table A-3 CO2 13.9% vol).
- For W0949, selected tier B NON-PETROL `L0582` over tier C petrol `L0148` per R3 ("lowest tier letter (A best), petrol before NON-PETROL").

## Pre-existing changes preserved
- None (clean working tree before First action).

## Rollback
- Remove the four untracked files listed in `## Files changed`.

## Remaining risks or uncertainties
- None; all 23 claims are ruled and pass `ruling.py check T-AUD-304`.
