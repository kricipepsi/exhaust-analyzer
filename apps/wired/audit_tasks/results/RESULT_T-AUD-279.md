# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-279.md` via `build_prompt.py build T-AUD-279` (13 claims: `RK0003`–`RK0066`) and replaced the TOPIC placeholder with the R2 Topic header, 5 R3 numbered questions covering all 13 claim IDs grouped by physical/unit quantity without stating expected values, and the R4 `Sources to try first: ` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-279.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-279.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-279.md` (created)

## Commands executed
- Preconditions check (`Test-Path` on required files + `git status --porcelain` + `git branch --show-current`)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-279`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-279` (before edit: exit 1; after edit: exit 0)
- `git status --porcelain`

## Validation evidence
- `build_prompt.py check T-AUD-279`: `OK T-AUD-279: 13 claims, 5 questions` (exit 0)
- `git status --porcelain`: lists only the three files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-279` printed `OK T-AUD-279: 13 claims, 5 questions` and exited 0. |
| 2 | MET | Topic section contains R2's three lines, 5 numbered questions covering all 13 claim IDs without stating expected values (R3), and R4's `Sources to try first: ` line; petrol-only (R5). |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 13 claims into 5 numbered questions: (1) dry air & ideal gas constants (`RK0003`, `RK0049`, `RK0050`), (2) 4-stroke engine cycle & time/MAF factors (`RK0004`, `RK0065`, `RK0066`), (3) temperature unit conversions (`RK0005`, `RK0024`, `RK0025`), (4) pressure & mass airflow conversions (`RK0026`, `RK0027`, `RK0028`), and (5) fraction-to-percent scaling (`RK0006`).
- Included `NIST SP 811` alongside automotive/OBD sources (`Bosch Automotive Handbook`, `SAE J1979` and `SAE J1930`, 1990-2010 petrol OEM workshop manuals, `ASE L1 study guide`) because many claims in this slice are SI/imperial unit conversion and physical constants.

## Pre-existing changes preserved
- None (working tree was clean at baseline).

## Rollback
- Remove the three untracked files created in `### Files to touch ###`.

## Remaining risks or uncertainties
- None.
