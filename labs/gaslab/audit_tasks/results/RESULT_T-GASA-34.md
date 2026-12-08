# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-34.md` via `build_prompt.py build T-GASA-34` (20 open `DIAGNOSTIC_THRESHOLD` claims: W1667, W1669-W1672, W1674-W1678, W1682-W1684, W1686-W1690, W1692-W1693) and replaced the TOPIC placeholder with the R2-R5 Topic section containing 6 quantity-grouped questions and a 7-source `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-34.md` (created via `build_prompt.py`, then Topic section written)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-34.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-34.md` (created)

## Commands executed
- `git branch --show-current` -> `agy/T-GASA-34`
- `git status --porcelain` -> empty before First action
- Preconditions check on `research_prompts/build_prompt.py`, `research_prompts/slices.csv`, `claims.csv`, `verdicts.csv`, `C:/4DApp/external_research/_template_header.md` -> `checked`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-34` -> `wrote RESEARCH_T-GASA-34.md: 20 claims`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-34` (baseline) -> exit 1 (6 expected FAIL lines)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-34` (final) -> exit 0, `OK T-GASA-34: 20 claims, 6 questions`
- `git status --porcelain` (final) -> only the three authorized files

## Validation evidence
- `build_prompt.py check T-GASA-34` exited 0 and printed `OK T-GASA-34: 20 claims, 6 questions` (P1).
- `git status --porcelain` showed only `labs/gaslab/audit_tasks/progress_notes/T-GASA-34.md`, `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-34.md`, and `labs/gaslab/audit_tasks/results/RESULT_T-GASA-34.md`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `build_prompt.py check T-GASA-34` exited 0 with `OK T-GASA-34: 20 claims, 6 questions` |
| 2. Topic section holds R2's three lines, 3 to 8 numbered questions, and R4's line; no question states a value as expected answer (R3) | MET | Verified in `RESEARCH_T-GASA-34.md`: R2 heading/row/paragraph present, 6 numbered questions (O2, lambda, HC, CO, CO2, NOx) with no expected values, and R4 `Sources to try first:` line with 7 petrol sources |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only the three created files |

## Decisions the task did not specify
- Grouped the 20 claims into 6 numbered questions by exhaust gas/ratio quantity (1: O2, 2: lambda, 3: HC, 4: CO, 5: CO2, 6: NOx) to satisfy R3's 3-8 question range cleanly.

## Pre-existing changes preserved
- None (worktree was clean at start).

## Rollback
- Remove the three untracked files (`RESEARCH_T-GASA-34.md`, `progress_notes/T-GASA-34.md`, `RESULT_T-GASA-34.md`).

## Remaining risks or uncertainties
- None.
