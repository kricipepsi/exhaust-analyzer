# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-37.md` via `build_prompt.py build T-GASA-37` (17 claims: `W0224`–`W0262`) and replaced the `TOPIC` placeholder with the R2–R5 `## Topic` section: the required heading, `Row: T-GASA-37` line, a 2-line scope paragraph, 6 numbered petrol-only questions grouped by gas/quantity (`NOx`, `HC`, `CO`, `CO2`, `O2`, `lambda`) covering all 17 claim IDs without stating expected values, and the `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-37.md` (created via `build_prompt.py build T-GASA-37`, then `TOPIC` placeholder replaced)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-37.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-37.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-37` -> `wrote RESEARCH_T-GASA-37.md: 17 claims` (exit 0)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-37` -> `OK T-GASA-37: 17 claims, 6 questions` (exit 0)
- `git status --porcelain` -> only the three files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-GASA-37` exited 0 and printed `OK T-GASA-37: 17 claims, 6 questions` (P1).
- `git status --porcelain` listed only `labs/gaslab/audit_tasks/progress_notes/T-GASA-37.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-37.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-37.md`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-37` printed `OK T-GASA-37: 17 claims, 6 questions` and exited 0. |
| 2 | MET | `RESEARCH_T-GASA-37.md` contains R2's three lines, 6 numbered petrol-only questions covering all 17 claim IDs without stating expected values, and R4's `Sources to try first:` line. |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 17 claims into 6 questions by gas/quantity (`NOx`, `HC`, `CO`, `CO2`, `O2`, `lambda`) to match R3's one-gas-per-question guidance within the 3–8 question range.

## Pre-existing changes preserved
`git status --porcelain` was empty before First action; no pre-existing changes existed.

## Rollback
Remove the three untracked files (`RESEARCH_T-GASA-37.md`, `progress_notes/T-GASA-37.md`, `results/RESULT_T-GASA-37.md`) in the worktree.

## Remaining risks or uncertainties
None.
