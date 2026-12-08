# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-43.md` via `build_prompt.py build T-GASA-43` (22 claims: `W0560`-`W0585`) and replaced the `TOPIC` placeholder with the R2-R5 Topic section containing 6 quantity-grouped petrol-only questions covering all 22 claim IDs without stating expected values, plus `Sources to try first: `.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-43.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-43.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-43.md` (created)

## Commands executed
- `git branch --show-current; git status --porcelain`
- `Push-Location labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-43; Pop-Location`
- `Push-Location labs/gaslab/audit_tasks/wikiaudit; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-43; Pop-Location`
- `git status --porcelain`

## Validation evidence
- `build_prompt.py build T-GASA-43`: `wrote RESEARCH_T-GASA-43.md: 22 claims` (exit 0).
- `build_prompt.py check T-GASA-43`: `OK T-GASA-43: 22 claims, 6 questions` (exit 0).
- `git status --porcelain`: shows only the three files in `### Files to touch ###`.

## Criteria
- 1: `MET` — `build_prompt.py check T-GASA-43` printed `OK T-GASA-43: 22 claims, 6 questions` and exited 0.
- 2: `MET` — Topic section contains R2's header, `Row: T-GASA-43 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-43_<date>.<tool>.md.`, a 3-line summary paragraph, 6 numbered questions covering all 22 claim IDs without stating expected values, and R4's `Sources to try first: ` line (petrol-only per R5).
- 3: `MET` — `git status --porcelain` lists only the three files in `### Files to touch ###`.

## Decisions the task did not specify
- Grouped the 22 claims into 6 questions by quantity: HC (`W0561, W0573, W0579`), CO (`W0565, W0569, W0574, W0584, W0580`), CO2 (`W0575, W0581`), O2 (`W0576`), lambda (`W0560, W0562, W0566, W0570, W0577, W0585, W0582`), and fuel trims STFT/LTFT (`W0567, W0568, W0578, W0583`).
- Followed `T-GASA-43.go.txt` lane overrides: worked in `C:\4DApp\.agy\T-GASA-43` on branch `agy/T-GASA-43`, made no git commits, and omitted the git branch/log paste.

## Pre-existing changes preserved
none (starting `git status --porcelain` was empty)

## Rollback
Remove the three untracked files (`RESEARCH_T-GASA-43.md`, `progress_notes/T-GASA-43.md`, `RESULT_T-GASA-43.md`).

## Remaining risks or uncertainties
none
