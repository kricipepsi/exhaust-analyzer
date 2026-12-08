# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-45.md` via `build_prompt.py build T-GASA-45` (22 claims, W0612-W0633) and replaced the TOPIC placeholder with the R2-R5 Topic section: topic heading, `Row: T-GASA-45` line, petrol five-gas/OBD-II (1990-2010) context paragraph, 5 quantity-grouped questions (HC, CO, lambda, O2, NOx) covering all 22 claim IDs without stating expected values, and the `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-45.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-45.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-45.md` (created)

## Commands executed
- `git branch --show-current` -> `agy/T-GASA-45`
- `git status --porcelain` (pre-build) -> empty
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-45` -> `wrote RESEARCH_T-GASA-45.md: 22 claims`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-45` (pre-edit baseline) -> `FAIL T-GASA-45: ...` (6 failures, expected)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-45` (post-edit) -> `OK T-GASA-45: 22 claims, 5 questions` (exit 0)

## Validation evidence
`build_prompt.py check T-GASA-45` exited 0 and printed `OK T-GASA-45: 22 claims, 5 questions`, confirming the untouched template header, untouched 22-claim table, Topic heading, Row line, >= 3 numbered questions, `Sources to try first:` line, and coverage of all 22 claim IDs (W0612-W0633).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-45` printed `OK T-GASA-45: 22 claims, 5 questions` and exited 0. |
| 2 | MET | Topic section contains R2's heading, Row line, <=5-line paragraph, 5 numbered questions covering W0612-W0633 with no expected values (R3), R4's `Sources to try first:` line, and petrol-only scope (R5). |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 22 claims into 5 questions by measured quantity (HC, CO, lambda, O2, NOx) so each question covers one gas across the relevant fault conditions and speeds.

## Pre-existing changes preserved
None; working tree was clean before First action.

## Rollback
Remove the three created untracked files (`RESEARCH_T-GASA-45.md`, `progress_notes/T-GASA-45.md`, `results/RESULT_T-GASA-45.md`).

## Remaining risks or uncertainties
None.
