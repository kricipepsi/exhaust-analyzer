# Result

## Status
completed

## Summary
Built and completed `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-41.md` for the 24 open `DIAGNOSTIC_THRESHOLD` claims in slice `T-GASA-41` (W0435–W0457, W0460; fault atlas part A, wiki 05, part 2 of 3). Replaced the TOPIC placeholder with the R2 metadata/intro, 7 quantity-grouped petrol-only questions covering all 24 claim IDs without stating expected values (R3, R5), and the R4 `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-41.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-41.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-41.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-41` -> `wrote RESEARCH_T-GASA-41.md: 24 claims` (exit 0)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-41` (pre-edit baseline) -> exit 1 (intended failures)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-41` (post-edit) -> `OK T-GASA-41: 24 claims, 7 questions` (exit 0)
- `git status --porcelain` -> only the three files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-GASA-41` exited 0 and printed `OK T-GASA-41: 24 claims, 7 questions` (P1).
- `git status --porcelain` listed only `labs/gaslab/audit_tasks/progress_notes/T-GASA-41.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-41.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-41.md`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-41` exited 0 with `OK T-GASA-41: 24 claims, 7 questions` (P1). |
| 2 | MET | `RESEARCH_T-GASA-41.md` Topic section holds R2's three lines, 7 numbered questions covering all 24 claim IDs with no expected values (R3, R5), and R4's `Sources to try first:` line. |
| 3 | MET | `git status --porcelain` lists only the 3 paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 24 claims into 7 quantity-based questions: O2 (W0435, W0443, W0453), lambda / closed-loop lambda (W0436, W0439, W0444, W0455, W0457, W0460), triangle sum (W0437, W0449), NOx (W0438, W0448, W0454, W0456), HC (W0440, W0445, W0450), CO (W0441, W0446, W0451), and CO2 (W0442, W0447, W0452).

## Pre-existing changes preserved
- None (`git status --porcelain` was clean at start).

## Rollback
- Remove the three untracked files (`RESEARCH_T-GASA-41.md`, `progress_notes/T-GASA-41.md`, `results/RESULT_T-GASA-41.md`).

## Remaining risks or uncertainties
- None.
