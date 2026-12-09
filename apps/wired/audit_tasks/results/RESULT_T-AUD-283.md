# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-283.md` via `build_prompt.py build T-AUD-283` (21 claims: `RK0267`, `RK0270`-`RK0274`, `RK0276`-`RK0290`) and replaced the TOPIC placeholder with the R2-R5 Topic section containing 7 petrol-only numbered questions grouped by quantity and `Sources to try first: ...`.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-283.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-283.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-283.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-283` (from `labs/gaslab/audit_tasks/wikiaudit`) -> `wrote RESEARCH_T-AUD-283.md: 21 claims`, exit 0
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-283` (from `labs/gaslab/audit_tasks/wikiaudit`, pre-edit) -> `FAIL T-AUD-283` (6 expected failures)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-283` (from `labs/gaslab/audit_tasks/wikiaudit`, post-edit) -> `OK T-AUD-283: 21 claims, 7 questions`, exit 0
- `git status --porcelain` (from `labs/gaslab/audit_tasks/wikiaudit`) -> only the three files in `### Files to touch ###`

## Validation evidence
- `OK T-AUD-283: 21 claims, 7 questions` (exit 0), confirming header/table integrity, Topic heading, `Row: T-AUD-283` line, 7 numbered questions (>= 3), `Sources to try first: ` line, and coverage of all 21 claim IDs.
- `git status --porcelain` lists only the three authorised paths in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `build_prompt.py check T-AUD-283` printed `OK T-AUD-283: 21 claims, 7 questions` and exited 0 |
| 2. Topic section holds R2's three lines, 3-8 numbered questions, R4's line; no expected value stated | MET | Inspected `RESEARCH_T-AUD-283.md`: R2 lines, 7 questions covering all 21 IDs without expected values, and R4 sources line present |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only `RESEARCH_T-AUD-283.md`, `progress_notes/T-AUD-283.md`, and `results/RESULT_T-AUD-283.md` |

## Decisions the task did not specify
- Grouped the 21 claims into 7 numbered questions by quantity (`fuel_rail_pressure_load_kpa`; `co2_idle_pct` + `tailpipe_o2_elevation_pct`; `downstream_o2_v` + `propane_trim_shift_pct`; stored/pending/permanent DTC counts; `mode06_min_margin_pct`; `warmup_cycles_since_clear` + `miles_since_clear`; VIN length) to stay within the 3-8 question range.

## Pre-existing changes preserved
- None (`git status --porcelain` was clean at baseline).

## Rollback
- Delete the three untracked files created in this task (`RESEARCH_T-AUD-283.md`, `progress_notes/T-AUD-283.md`, `results/RESULT_T-AUD-283.md`).

## Remaining risks or uncertainties
- None.
