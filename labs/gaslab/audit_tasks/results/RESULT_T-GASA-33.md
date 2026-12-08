# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-33.md` for the 24 open `DIAGNOSTIC_THRESHOLD` claims of slice T-GASA-33 (W1606–W1666) and replaced the TOPIC placeholder with the R2–R5 Topic section containing 6 quantity-grouped questions covering all 24 claim IDs and 6 petrol workshop/OBD/analyser sources.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-33.md` (created via `build_prompt.py build T-GASA-33`, then edited to add Topic section)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-33.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-33.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-33` → exit 0 (`wrote RESEARCH_T-GASA-33.md: 24 claims`)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-33` (before edit) → exit 1 (6 expected failures)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-33` (after edit) → exit 0 (`OK T-GASA-33: 24 claims, 6 questions`)
- `git status --porcelain` → lists only the 3 files in `### Files to touch ###`

## Validation evidence
- `check T-GASA-33` printed `OK T-GASA-33: 24 claims, 6 questions` and exited 0 (P1).
- `git status --porcelain` listed only the 3 authorised files.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-33` exited 0 and printed `OK T-GASA-33: 24 claims, 6 questions` (P1) |
| 2 | MET | Topic section holds R2's 3 lines, 6 numbered questions (within 3–8) naming all 24 claim IDs without stating expected values (R3), and R4's `Sources to try first:` line |
| 3 | MET | `git status --porcelain` lists only the 3 paths of `### Files to touch ###` |

## Decisions the task did not specify
- Grouped the 24 claims into 6 questions by gas/lambda quantity (`CO2`, `NOx`, `lambda`, `HC`, `CO`, `O2`), which falls within R3's 3–8 question range.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
Remove the three untracked files (`RESEARCH_T-GASA-33.md`, `progress_notes/T-GASA-33.md`, `RESULT_T-GASA-33.md`).

## Remaining risks or uncertainties
None.
