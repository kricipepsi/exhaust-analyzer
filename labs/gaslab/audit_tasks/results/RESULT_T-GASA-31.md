# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-31.md` via `build_prompt.py build T-GASA-31` (24 claims) and replaced the `TOPIC` placeholder with the R2–R5 Topic section containing 6 quantity-grouped questions covering all 24 claim IDs (`W1528`, `W1542`–`W1553`, `W1555`–`W1559`, `W1563`–`W1567`, `W1569`) and the `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-31.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-31.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-31.md` (created)

## Commands executed
- `(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ"); git branch --show-current; git status --porcelain`
- `C:\4DApp\.venv\Scripts\python.exe -I research_prompts\build_prompt.py build T-GASA-31`
- `C:\4DApp\.venv\Scripts\python.exe -I research_prompts\build_prompt.py check T-GASA-31`
- `git status --porcelain`

## Validation evidence
- `build_prompt.py build T-GASA-31`: `wrote RESEARCH_T-GASA-31.md: 24 claims` (exit 0).
- `build_prompt.py check T-GASA-31`: `OK T-GASA-31: 24 claims, 6 questions` (exit 0).
- `git status --porcelain`: lists only the three files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `OK T-GASA-31: 24 claims, 6 questions`, exit 0 |
| 2. Topic section holds R2's three lines, 3 to 8 numbered questions and R4's line; no question states expected value | MET | Verified in `RESEARCH_T-GASA-31.md`: R2 lines, 6 numbered questions covering all 24 claims without expected values, R4 sources line, R5 petrol-only scope |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only `RESEARCH_T-GASA-31.md`, `progress_notes/T-GASA-31.md`, `results/RESULT_T-GASA-31.md` |

## Decisions the task did not specify
- Grouped the 24 claims into 6 numbered questions by gas/quantity (HC, CO, CO2, O2, NOx, lambda) rather than by fault rule, keeping each question focused on a single quantity as R3 specifies.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
Remove the three newly created untracked files (`RESEARCH_T-GASA-31.md`, `progress_notes/T-GASA-31.md`, `results/RESULT_T-GASA-31.md`).

## Remaining risks or uncertainties
None.
