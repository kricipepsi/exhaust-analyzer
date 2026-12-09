# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-271.md` via `build_prompt.py build T-AUD-271` (21 claims: `CK0039`–`CK0041`, `CK1436`–`CK1438`, `CK1440`–`CK1444`, `CK1480`–`CK1483`, `CK1485`–`CK1490`) and replaced the TOPIC placeholder with the R2 Topic section, 6 numbered petrol-only questions covering all 21 claim IDs without stating expected values (R3/R5), and R4's `Sources to try first:` line. Verified with `build_prompt.py check T-AUD-271` and `git status --porcelain`.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-271.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-271.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-271.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-271` (from `labs/gaslab/audit_tasks/wikiaudit`)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-271` (from `labs/gaslab/audit_tasks/wikiaudit`)
- `git status --porcelain`

## Validation evidence
- `build_prompt.py build T-AUD-271` printed `wrote RESEARCH_T-AUD-271.md: 21 claims` (P0), exit 0.
- `build_prompt.py check T-AUD-271` printed `OK T-AUD-271: 21 claims, 6 questions` (P1), exit 0.
- `git status --porcelain` lists only the three files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-271` printed `OK T-AUD-271: 21 claims, 6 questions` and exited 0. |
| 2 | MET | `RESEARCH_T-AUD-271.md` Topic section holds R2's lines, 6 numbered questions covering all 21 claim IDs without expected values, and R4's `Sources to try first:` line (petrol only per R5). |
| 3 | MET | `git status --porcelain` lists only `apps/wired/audit_tasks/progress_notes/T-AUD-271.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-271.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-271.md`. |

## Decisions the task did not specify
- Grouped the 21 claims into 6 numbered questions by quantity/source: engine-out CO/HC baselines (`CK0039`–`CK0041`), RepairPal rough-idle frequencies (`CK1436`–`CK1438`), CarMD CEL repair shares (`CK1440`–`CK1444`), certified warm-engine baselines (`CK1480`–`CK1483`), ignition coil / secondary-insulation breakdown deltas (`CK1485`–`CK1489`), and vacuum leak HC delta (`CK1490`).

## Pre-existing changes preserved
- None (`git status --porcelain` was clean before First action).

## Rollback
- Delete the three untracked files (`RESEARCH_T-AUD-271.md`, `progress_notes/T-AUD-271.md`, `results/RESULT_T-AUD-271.md`).

## Remaining risks or uncertainties
- None.
