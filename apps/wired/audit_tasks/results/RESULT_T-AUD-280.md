# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-280.md` for the 25 open code-literal claims of slice T-AUD-280 (`RK0015`–`RK0208`) and replaced the TOPIC placeholder with the R2–R5 Topic section containing 8 numbered questions grouped by sensor/PID quantity and the R4 `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-280.md` (created via `build_prompt.py build T-AUD-280`, then Topic section written)
- `apps/wired/audit_tasks/progress_notes/T-AUD-280.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-280.md` (created)

## Commands executed
- Preconditions check (`Test-Path` on `build_prompt.py`, `slices.csv`, `claims.csv`, `verdicts.csv`, `claims_rest.csv`, `_template_header.md`) -> `checked`
- `git status --porcelain` -> empty
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-280` -> `wrote RESEARCH_T-AUD-280.md: 25 claims`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-280` (baseline before edit) -> exit 1, 6 `FAIL T-AUD-280` lines
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-280` (after edit) -> `OK T-AUD-280: 25 claims, 8 questions` (exit 0)
- `git status --porcelain` -> only the three files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-AUD-280` exited 0 and printed `OK T-AUD-280: 25 claims, 8 questions` (P1).
- `git status --porcelain` listed only the three deliverables in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-280` exited 0 and printed `OK T-AUD-280: 25 claims, 8 questions` |
| 2 | MET | Topic section holds R2's three lines + paragraph, 8 numbered questions naming all 25 claim IDs without stating expected values (R3), R4's `Sources to try first:` line, and petrol-only scope (R5) |
| 3 | MET | `git status --porcelain` lists only the three paths of `### Files to touch ###` |

## Decisions the task did not specify
- Grouped the 25 claims into 8 questions by sensor/PID quantity (narrowband O2 voltage; engine speed; coolant and intake air temperatures; calculated engine load and throttle position; mass airflow; manifold vacuum/pressure; short-term fuel trim; control module voltage).
- Per `T-AUD-280.go.txt` lane rules, worked on `agy/T-AUD-280`, made no git commits, and omitted git branch/log paste.

## Pre-existing changes preserved
- None (working tree was clean at start).

## Rollback
- Remove the three created untracked files in `### Files to touch ###`.

## Remaining risks or uncertainties
- None.
