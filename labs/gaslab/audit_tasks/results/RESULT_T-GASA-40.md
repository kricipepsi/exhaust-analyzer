# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-40.md` via `build_prompt.py build T-GASA-40` (24 claims: `W0408`–`W0421`, `W0424`–`W0432`, `W0434`) and replaced the `<!-- TOPIC -->` placeholder with the R2–R5 Topic section containing 7 numbered questions grouped by quantity (CO, CO2, O2, HC, NOx, lambda, CO+O2 triangle sum) and a `Sources to try first: ` line for 1990-2010 petrol sources. `build_prompt.py check T-GASA-40` passes with `OK T-GASA-40: 24 claims, 7 questions` (exit 0).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-40.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-40.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-40.md` (created, this file)

## Commands executed
- Preconditions + First action: `build_prompt.py build T-GASA-40` -> `wrote RESEARCH_T-GASA-40.md: 24 claims` (exit 0)
- Baseline check: `build_prompt.py check T-GASA-40` -> 6 `FAIL T-GASA-40:` lines (exit 1)
- Verification step 1: `build_prompt.py check T-GASA-40` -> `OK T-GASA-40: 24 claims, 7 questions` (exit 0)
- Verification step 2: `git status --porcelain`

## Validation evidence
```text
OK T-GASA-40: 24 claims, 7 questions
EXIT:0
```
Baseline decisive failures (6 `FAIL T-GASA-40:` lines for missing Topic section and 24 uncovered claim IDs) are absent after the edit.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-40` printed `OK T-GASA-40: 24 claims, 7 questions` and exited 0 |
| 2 | MET | Topic section holds R2's header, Row line, and 3-line paragraph; 7 numbered questions (R3) covering all 24 claims by quantity without expected values; R4's `Sources to try first: ` line; petrol-only (R5) |
| 3 | MET | `git status --porcelain` showed only `progress_notes/T-GASA-40.md` and `research_prompts/RESEARCH_T-GASA-40.md` prior to writing this `RESULT_T-GASA-40.md` |

## Decisions the task did not specify
- Grouped the 24 claims into 7 quantity-based questions: (1) CO, (2) CO2, (3) O2, (4) HC, (5) NOx, (6) lambda, (7) CO+O2 triangle sum.

## Pre-existing changes preserved
`git status --porcelain` was empty at the start; no pre-existing changes existed.

## Rollback
Remove the three untracked files (`RESEARCH_T-GASA-40.md`, `progress_notes/T-GASA-40.md`, `results/RESULT_T-GASA-40.md`).

## Remaining risks or uncertainties
None.
