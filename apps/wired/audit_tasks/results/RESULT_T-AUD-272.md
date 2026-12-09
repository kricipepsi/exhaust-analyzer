# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-272.md` via `build_prompt.py build T-AUD-272` and replaced the TOPIC placeholder with the R2-R5 Topic section covering all 21 claims (`CK1491`-`CK1511`) grouped by quantity into 6 numbered questions. Verified with `build_prompt.py check T-AUD-272` (`OK T-AUD-272: 21 claims, 6 questions`, exit 0).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-272.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-272.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-272.md` (created)

## Commands executed
- `git branch --show-current` -> `agy/T-AUD-272`
- `git status --porcelain` -> clean before build
- Preconditions check -> `checked`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-272` -> `wrote RESEARCH_T-AUD-272.md: 21 claims` (P0)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-272` -> `OK T-AUD-272: 21 claims, 6 questions` (P1, exit 0)
- `git status --porcelain` -> lists only the three files in `### Files to touch ###`

## Validation evidence
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-272` exited 0 and printed `OK T-AUD-272: 21 claims, 6 questions`.
- `git status --porcelain` listed only the three untracked files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-272` exited 0 and printed `OK T-AUD-272: 21 claims, 6 questions` (P1). |
| 2 | MET | `RESEARCH_T-AUD-272.md` Topic section contains R2's header, blank line, `Row: T-AUD-272 ...` line, 3-line intro paragraph, 6 numbered questions covering all 21 claims without stating expected values (R3), and R4's `Sources to try first:` line; petrol-only (R5). |
| 3 | MET | `git status --porcelain` lists only the three paths of `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 21 claims into 6 numbered questions by `quantity` (`CO delta`, `HC delta`, `NOx delta`, `lambda level`, `STFT level`, `fuel consumption delta`), placing each claim ID in parentheses beside its condition.

## Pre-existing changes preserved
- None; working tree was clean before First action.

## Rollback
- Remove the three untracked files (`RESEARCH_T-AUD-272.md`, `T-AUD-272.md`, `RESULT_T-AUD-272.md`).

## Remaining risks or uncertainties
- None.
