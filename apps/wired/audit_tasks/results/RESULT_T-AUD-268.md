# Result

## Status
completed

## Summary
Authored the Topic section (R2–R5) of `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-268.md` covering all 15 open code-literal claims (`GK0059`–`GK0184`) across 6 quantity-grouped questions.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-09T00:01:07Z | 2026-12-09T00:01:42Z | 0.6 | ABSENT |

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-268.md` (created via `build_prompt.py build T-AUD-268`, then Topic section written)
- `apps/wired/audit_tasks/progress_notes/T-AUD-268.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-268.md` (created)

## Commands executed
- `git branch --show-current` → `agy/T-AUD-268`
- Preconditions file check → `checked` (0 missing)
- `git status --porcelain` (before build) → empty
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-268` → `wrote RESEARCH_T-AUD-268.md: 15 claims`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-268` (baseline) → exit 1 (missing Topic section, 0 questions, 15 missing claim ids)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-268` (post-edit) → `OK T-AUD-268: 15 claims, 6 questions`, exit 0
- `git status --porcelain` (verification) → only the three files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-AUD-268`: `OK T-AUD-268: 15 claims, 6 questions` (exit 0)
- `git status --porcelain`: lists only `apps/wired/audit_tasks/progress_notes/T-AUD-268.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-268.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-268.md`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `OK T-AUD-268: 15 claims, 6 questions` (exit 0) |
| 2. Topic section holds R2's three lines, 3 to 8 numbered questions and R4's line; no question states a value as the expected answer (R3) | MET | Verified in `RESEARCH_T-AUD-268.md`: R2 header/row/intro lines, 6 numbered questions covering all 15 claim ids without expected values, R4 `Sources to try first: ` line, R5 petrol-only |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only the 3 expected files |

## Decisions the task did not specify
- Grouped the 15 claims into 6 numbered questions by quantity and operating condition (HC mechanical/cam timing, CO retarded cam/lean branch, CO turbocharger oil seal, lambda turbocharger oil seal vs severe oil burning, lambda vacuum leak/worn valve seals, chemical lambda wideband O2 sensor bias).

## Pre-existing changes preserved
none

## Rollback
`git restore --source=HEAD -- apps/wired/audit_tasks/progress_notes/T-AUD-268.md apps/wired/audit_tasks/results/RESULT_T-AUD-268.md labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-268.md` (or remove untracked files).

## Remaining risks or uncertainties
none
