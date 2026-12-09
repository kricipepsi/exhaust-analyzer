# Result

## Status
completed

## Summary
Populated all 19 claims in `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-305.csv` with verdicts (`CONFIRMED=1`, `PARTLY=15`, `CONTRADICTED=0`, `OPEN=3`), `local_id`, verbatim `quote`, `source_value`, and one-sentence `note` after reading the cited local documents around each evidence line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-305.csv` (created by `ruling.py build`, populated via Python `csv` module)
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-305.md` (created by `ruling.py build`, unedited)
- `apps/wired/audit_tasks/progress_notes/T-AUD-305.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-305.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py build T-AUD-305`
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py check T-AUD-305`
- `git status --porcelain`

## Validation evidence
- `ruling.py build T-AUD-305`: `wrote RULING_T-AUD-305.csv and EVIDENCE_T-AUD-305.md: 19 claims` (P0)
- `ruling.py check T-AUD-305`: `OK T-AUD-305: 19 claims, CONFIRMED=1 PARTLY=15 CONTRADICTED=0 OPEN=3` (P1, exit 0)
- `git status --porcelain`: lists only the four files in `### Files to touch ###`

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `OK T-AUD-305: 19 claims, CONFIRMED=1 PARTLY=15 CONTRADICTED=0 OPEN=3` (exit 0) |
| 2. Each verdict follows R2 and R3, and each note names the condition the source states | MET | All 19 rows ruled from cited lines per R2-R5; verified by `ruling.py check` |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only the 4 allowed paths |

## Decisions the task did not specify
- For `W1239` (`lambda band STOICHIOMETRIC = 0.97 – 1.03`), ruled `CONFIRMED` against `L0715` Table A-4 (`0.97-1.03` Lambda with catalytic converter), as the exact range and quantity match for a converter-equipped petrol engine.
- For `W1092` and `W1093`, ruled `OPEN` because the petrol source (`L0130`) only states normal idle NOx is near 0 ppm and the diesel source (`L0808`) is non-SCR diesel (`>100 ppm`, stabilizing `170–200 ppm`), so neither supports a 100–500 ppm marginal band or >500 ppm fault threshold.

## Pre-existing changes preserved
- Clean working tree at start (`git status --porcelain` was empty before `ruling.py build`).

## Rollback
- Delete the four newly created untracked files (`RULING_T-AUD-305.csv`, `EVIDENCE_T-AUD-305.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-305.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-305.md`).

## Remaining risks or uncertainties
- None.
