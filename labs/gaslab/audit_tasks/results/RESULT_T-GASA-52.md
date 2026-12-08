# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-52.md` via `build_prompt.py build T-GASA-52` (16 claims: `W0933`, `W0937`, `W0938`, `W0943`–`W0955`) and replaced the TOPIC placeholder with the R2–R5 Topic section containing 7 quantity-grouped questions and petrol-only workshop/OBD/analyser sources.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-52.md` (created via `build_prompt.py build T-GASA-52`, Topic section edited per R2–R5)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-52.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-52.md` (created)

## Commands executed
- `Set-Location labs\gaslab\audit_tasks\wikiaudit; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-52` -> `wrote RESEARCH_T-GASA-52.md: 16 claims` (exit 0)
- `Set-Location labs\gaslab\audit_tasks\wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-52` -> `OK T-GASA-52: 16 claims, 7 questions` (exit 0)
- `git status --porcelain` -> lists only the three files in `### Files to touch ###`

## Validation evidence
- Decisive check `build_prompt.py check T-GASA-52` failed before editing (exit 1: TOPIC placeholder present, 0 questions, 16 missing claim IDs) and passed after editing with `OK T-GASA-52: 16 claims, 7 questions` (exit 0).

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `build_prompt.py check T-GASA-52` printed `OK T-GASA-52: 16 claims, 7 questions` (exit 0) |
| 2. Topic section holds R2's three lines, 3 to 8 numbered questions and R4's line; no question states expected answer (R3) | MET | `RESEARCH_T-GASA-52.md` has R2 heading, Row line, 2-line paragraph, 7 numbered questions covering all 16 claim IDs without expected values, and `Sources to try first:` |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only `RESEARCH_T-GASA-52.md`, `progress_notes/T-GASA-52.md`, and `results/RESULT_T-GASA-52.md` |

## Decisions the task did not specify
- Grouped the 16 claims into 7 numbered questions by measured quantity (ECT, gas triangle sum, O2, CO, HC, CO2, lambda) to fit R3's 3–8 question range and quantity-grouping rule.

## Pre-existing changes preserved
- None (`git status --porcelain` was empty at start).

## Rollback
- Remove the three created untracked files under `labs/gaslab/audit_tasks/`.

## Remaining risks or uncertainties
- None.
