# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-30.md` via `build_prompt.py build T-GASA-30` and replaced the TOPIC placeholder with the R2–R5 Topic section covering all 24 DIAGNOSTIC_THRESHOLD claims (`W1438`–`W1523`) grouped by quantity into 6 petrol-only questions.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-30.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-30.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-30.md` (created)

## Commands executed
- `Set-Location labs/gaslab/audit_tasks/wikiaudit; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-30`
- `Set-Location labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-30`
- `git status --porcelain`

## Validation evidence
- `build_prompt.py build T-GASA-30`: exit 0, `wrote RESEARCH_T-GASA-30.md: 24 claims` (P0).
- `build_prompt.py check T-GASA-30`: exit 0, `OK T-GASA-30: 24 claims, 6 questions` (P1), replacing the initial expected failure where the TOPIC placeholder was present and Topic lines/questions/claim IDs were missing.

## Criteria
- 1. `MET` — `build_prompt.py check T-GASA-30` exits 0 and prints `OK T-GASA-30: 24 claims, 6 questions`.
- 2. `MET` — Topic section contains R2's header, blank line, Row line, and 2-line petrol five-gas/OBD-II paragraph, 6 numbered questions (3–8 allowed) with no expected values stated (R3), `Sources to try first:` line (R4), and petrol-only scope (R5).
- 3. `MET` — `git status --porcelain` lists only the three paths in `### Files to touch ###`.

## Decisions the task did not specify
- Grouped the 24 claims into 6 quantity-based questions: (1) HC, (2) CO, (3) CO2 and combustion-triangle validity upper edge, (4) O2, (5) NOx, and (6) lambda.

## Pre-existing changes preserved
- Working tree was clean before starting; no pre-existing changes existed.

## Rollback
- Delete the three untracked files in `### Files to touch ###`.

## Remaining risks or uncertainties
- None.
