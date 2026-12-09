# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-270.md` using `build_prompt.py build T-AUD-270` (17 claims) and replaced the `<!-- TOPIC: ... -->` placeholder with the R2–R5 Topic section containing 8 petrol-only research questions covering all 17 claim IDs (`CK0028`–`CK0592`) without stating expected values, plus the `Sources to try first:` line. Verified with `build_prompt.py check T-AUD-270` (`OK T-AUD-270: 17 claims, 8 questions`, exit 0).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-270.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-270.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-270.md` (created)

## Commands executed
- `git branch --show-current` → `agy/T-AUD-270`
- `git status --porcelain` (baseline) → empty
- Preconditions file check → `checked`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-270` → `wrote RESEARCH_T-AUD-270.md: 17 claims`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-270` (pre-edit) → failed as intended (6 `FAIL T-AUD-270` lines)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-270` (post-edit) → `OK T-AUD-270: 17 claims, 8 questions` (exit 0)
- `git status --porcelain` (final) → lists only the 3 files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-AUD-270` exited 0 and printed `OK T-AUD-270: 17 claims, 8 questions`.
- `git status --porcelain` shows only the three files authorized by `### Files to touch ###`.

## Criteria
- 1: MET — `build_prompt.py check T-AUD-270` printed `OK T-AUD-270: 17 claims, 8 questions` (P1) and exited 0.
- 2: MET — Topic section has R2's exact heading, Row line, 3-line paragraph, 8 numbered questions (within 3–8) covering all 17 claim IDs with no expected values stated, and R4's `Sources to try first:` line (R5 petrol-only).
- 3: MET — `git status --porcelain` lists only the three paths of `### Files to touch ###`.

## Decisions the task did not specify
- Grouped the 17 claims into 8 questions by quantity/test: power-loss & misfire pathway (`CK0028, CK0029, CK0030`), lambda stoich window & truth filter (`CK0047, CK0139, CK0140, CK0141, CK0142`), lean & catalyst-overwhelmed lambda (`CK0365, CK0440`), ECT warm-up & overheating (`CK0129, CK0592`), control-module rail voltage (`CK0136, CK0137`), negative fuel trim (`CK0143`), downstream O2 voltage (`CK0403`), and idle MAP (`CK0469`).

## Pre-existing changes preserved
None (working tree was clean at baseline).

## Rollback
Remove the three newly created untracked files (`RESEARCH_T-AUD-270.md`, `progress_notes/T-AUD-270.md`, `RESULT_T-AUD-270.md`).

## Remaining risks or uncertainties
None.
