# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-32.md` via `build_prompt.py build T-GASA-32` (24 claims) and replaced the `<!-- TOPIC -->` placeholder with the R2-R5 Topic section: the required `## Topic:` heading, `Row: T-GASA-32` line, petrol five-gas/OBD-II context paragraph, 6 quantity-grouped questions covering all 24 claims (CO, CO2, O2, NOx, HC, lambda) without stating expected values, and the `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-32.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-32.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-32.md` (created)

## Commands executed
- `Push-Location labs/gaslab/audit_tasks/wikiaudit; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-32; Pop-Location` -> exit 0, `wrote RESEARCH_T-GASA-32.md: 24 claims` (P0)
- `Push-Location labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-32; Pop-Location` -> exit 0, `OK T-GASA-32: 24 claims, 6 questions` (P1)
- `git status --porcelain` -> lists only the three files in `### Files to touch ###`

## Validation evidence
- Before edit: `build_prompt.py check T-GASA-32` exited 1 with 6 failures (placeholder present, missing `## Topic: `, 0 numbered questions, missing `Sources to try first: `, missing `Row: T-GASA-32`, 24 unnamed claim IDs).
- After edit: `build_prompt.py check T-GASA-32` exited 0 and printed `OK T-GASA-32: 24 claims, 6 questions`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `OK T-GASA-32: 24 claims, 6 questions`, exit 0 |
| 2. Topic section holds R2's three lines, 3 to 8 numbered questions and R4's line; no expected values in questions | MET | `RESEARCH_T-GASA-32.md` lines 61-74: R2 lines, 6 numbered petrol-only questions naming all 24 claim IDs without values, and `Sources to try first:` line |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` outputs only `RESEARCH_T-GASA-32.md`, `progress_notes/T-GASA-32.md`, and `results/RESULT_T-GASA-32.md` |

## Decisions the task did not specify
- Grouped the 24 claims into 6 questions by quantity (`CO`, `CO2`, `O2`, `NOx`, `HC`, `lambda`).

## Pre-existing changes preserved
- None (working tree was clean at start).

## Rollback
- Delete the three untracked files (`RESEARCH_T-GASA-32.md`, `progress_notes/T-GASA-32.md`, `results/RESULT_T-GASA-32.md`).

## Remaining risks or uncertainties
- None.
