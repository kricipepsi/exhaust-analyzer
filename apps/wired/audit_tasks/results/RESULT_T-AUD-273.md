# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-273.md` via `build_prompt.py build T-AUD-273` (21 claims: `CK1512`–`CK1524`, `CK1526`–`CK1533`) and replaced the `<!-- TOPIC: ... -->` placeholder with the R2–R5 Topic section containing 5 quantity-grouped questions and the `Sources to try first:` line. Verified with `build_prompt.py check T-AUD-273`.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-273.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-273.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-273.md` (created)

## Commands executed
- `Set-Location labs/gaslab/audit_tasks/wikiaudit; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-273` -> `wrote RESEARCH_T-AUD-273.md: 21 claims` (exit 0)
- `Set-Location labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-273` -> `OK T-AUD-273: 21 claims, 5 questions` (exit 0)
- `Set-Location labs/gaslab/audit_tasks/wikiaudit; git status --porcelain` -> only the 3 files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-AUD-273` printed `OK T-AUD-273: 21 claims, 5 questions` and exited 0.
- `git status --porcelain` listed only the 3 expected untracked files.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-273` printed `OK T-AUD-273: 21 claims, 5 questions` and exited 0 (P1). |
| 2 | MET | Topic section holds R2's 3 parts, 5 numbered questions (`1.`–`5.`) naming all 21 claim IDs without stating expected values (R3), R4's `Sources to try first:` line, and petrol-only scope (R5). |
| 3 | MET | `git status --porcelain` lists only `apps/wired/audit_tasks/progress_notes/T-AUD-273.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-273.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-273.md`. |

## Decisions the task did not specify
- Grouped the 21 claims into 5 quantity-based questions (HC delta, CO delta/level, NOx delta, lambda level, fuel consumption delta) to satisfy R3's 3–8 question bound and grouping by quantity.

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
Remove the three newly created untracked files (`RESEARCH_T-AUD-273.md`, `progress_notes/T-AUD-273.md`, `results/RESULT_T-AUD-273.md`).

## Remaining risks or uncertainties
None.
