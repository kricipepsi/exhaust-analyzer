# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-276.md` via `build_prompt.py build T-AUD-276` for the 15 open code-literal claims (`CK1462`–`CK1476`) of slice `T-AUD-276` (rules of thumb in `labs/comlab/comlab/config/proposals/entries.yaml`, part 2 of 2), and replaced the TOPIC placeholder with the R2–R5 Topic section containing 3 numbered questions covering all 15 claim IDs and the `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-276.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-276.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-276.md` (created)

## Commands executed
1. Preconditions check in `labs/gaslab/audit_tasks/wikiaudit`: verified `research_prompts/build_prompt.py`, `research_prompts/slices.csv`, `claims.csv`, `verdicts.csv`, `apps/wired/audit_tasks/codeaudit/claims_rest.csv`, and `C:/4DApp/external_research/_template_header.md` -> `checked`
2. First action: `git status --porcelain` (clean) and `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-276` -> `wrote RESEARCH_T-AUD-276.md: 15 claims`
3. Pre-edit baseline check: `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-276` -> exit 1 (`FAIL T-AUD-276: ...`)
4. Verification step 1: `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-276` -> `OK T-AUD-276: 15 claims, 3 questions` (exit 0)
5. Verification step 2: `git status --porcelain` -> lists only the 3 files in `### Files to touch ###`.

## Validation evidence
- `build_prompt.py check T-AUD-276` exited 0 and printed `OK T-AUD-276: 15 claims, 3 questions` (matches P1).
- `git status --porcelain` showed only the three files authorized by `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-276` printed `OK T-AUD-276: 15 claims, 3 questions` and exited 0. |
| 2 | MET | Topic section holds R2's three lines, 3 numbered questions (within 3–8) naming all 15 claim IDs without stating expected values (R3), R4's `Sources to try first:` line, and petrol-only scope (R5). |
| 3 | MET | `git status --porcelain` lists only `RESEARCH_T-AUD-276.md`, `progress_notes/T-AUD-276.md`, and `results/RESULT_T-AUD-276.md`. |

## Decisions the task did not specify
- Grouped the 15 prior-probability-band claims into 3 numbered questions, one per symptom condition (`poor_economy_fuel_odor_sound`, `engine_dies_or_stalls`, `visible_exhaust_smoke`), so each question covers the competing root-cause categories for that symptom.

## Pre-existing changes preserved
- None; working tree was clean at start.

## Rollback
- Remove the three untracked files: `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-276.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-276.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-276.md`.

## Remaining risks or uncertainties
- None.
