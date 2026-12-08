# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-51.md` via `build_prompt.py build T-GASA-51` and replaced the TOPIC placeholder with the R2–R5 compliant Topic section covering all 16 open `DIAGNOSTIC_THRESHOLD` claims (`W0888`–`W0899`, `W0902`, `W0903`, `W0906`, `W0910`) across 8 quantity-grouped questions.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-51.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-51.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-51.md` (created)

## Commands executed
- `cd labs/gaslab/audit_tasks/wikiaudit; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-51` -> `wrote RESEARCH_T-GASA-51.md: 16 claims` (exit 0)
- `cd labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-51` (pre-edit) -> exit 1 (6 expected failures before replacing TOPIC placeholder)
- `cd labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-51` (post-edit) -> `OK T-GASA-51: 16 claims, 8 questions` (exit 0)
- `git status --porcelain` -> lists only the three files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-GASA-51` exited 0 with `OK T-GASA-51: 16 claims, 8 questions` (P1), confirming header integrity, table integrity, Topic header, Row line, 3–8 numbered questions, all 16 claim IDs referenced, and `Sources to try first: ` line.
- `git status --porcelain` confirms no extra files were created or modified.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-51` exited 0 and printed `OK T-GASA-51: 16 claims, 8 questions` (P1). |
| 2 | MET | `RESEARCH_T-GASA-51.md` Topic section has R2's three lines, 8 numbered questions (3–8) with no expected values stated (R3), and R4's `Sources to try first: ` line. |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 16 claims into 8 questions by quantity/test (O2, CO, HC, CO2, lambda, simultaneous O2+CO, fuel trims, pre-cat narrowband O2 sensor voltage) to stay within the 3–8 question limit while keeping each gas/sensor/test distinct.

## Pre-existing changes preserved
- None (working tree was clean at start).

## Rollback
- Delete the three untracked files: `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-51.md`, `labs/gaslab/audit_tasks/progress_notes/T-GASA-51.md`, and `labs/gaslab/audit_tasks/results/RESULT_T-GASA-51.md`.

## Remaining risks or uncertainties
- None.
