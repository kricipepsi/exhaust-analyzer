# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-47.md` via `build_prompt.py build T-GASA-47` (25 open `DIAGNOSTIC_THRESHOLD` claims, `W0697`–`W0708` and `W0710`–`W0722`) and replaced the TOPIC placeholder with the R2–R5 Topic section grouping all 25 claims into 7 quantity-based questions.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-47.md` (created by `build_prompt.py build`, then Topic section written per R2–R5)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-47.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-47.md` (created)

## Commands executed
1. Preconditions and baseline check (`git branch --show-current`, `git status --porcelain`, file existence check)
2. `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-47`
3. `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-47` (pre-edit baseline failure check)
4. `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-47` (post-edit verification)
5. `git status --porcelain`

## Validation evidence
- Pre-edit `build_prompt.py check T-GASA-47` exited 1 with 6 `FAIL T-GASA-47:` lines (placeholder present, missing Topic/Row/questions/Sources/claim ids).
- Post-edit `build_prompt.py check T-GASA-47` printed `OK T-GASA-47: 25 claims, 7 questions` and exited 0.
- `git status --porcelain` lists only the three files in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-47` printed `OK T-GASA-47: 25 claims, 7 questions` (P1) and exited 0. |
| 2 | MET | Topic section holds R2's lines, 7 numbered questions (R3) with no expected values stated, and R4's `Sources to try first:` line; petrol-only (R5). |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 25 claims into 7 questions by quantity (HC, CO, CO2, O2, NOx, lambda, total fuel trim), distinguishing MAP- and MAF-equipped conditions and idle vs. 2500 rpm / stress idle.

## Pre-existing changes preserved
- None (`git status --porcelain` was clean at baseline).

## Rollback
- Remove the three created untracked files (`RESEARCH_T-GASA-47.md`, `progress_notes/T-GASA-47.md`, `results/RESULT_T-GASA-47.md`).

## Remaining risks or uncertainties
- None.
