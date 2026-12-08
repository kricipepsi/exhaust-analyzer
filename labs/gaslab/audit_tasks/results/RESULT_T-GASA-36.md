# Result

## Status
completed

## Summary
Generated `RESEARCH_T-GASA-36.md` via `build_prompt.py build T-GASA-36` (17 claims: `W0186`, `W0188`–`W0193`, `W0198`, `W0200`–`W0201`, `W0203`, `W0208`, `W0210`–`W0214`) and replaced the TOPIC placeholder with the R2–R5 Topic section containing 6 petrol-only, quantity-grouped questions and a `Sources to try first:` line.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-36.md` (created)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-36.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-36.md` (created)

## Commands executed
- `Set-Location "C:\4DApp\.agy\T-GASA-36\labs\gaslab\audit_tasks\wikiaudit"; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-36`
- `Set-Location "C:\4DApp\.agy\T-GASA-36\labs\gaslab\audit_tasks\wikiaudit"; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-36` (pre-edit baseline failure check, and post-edit verification)
- `git status --porcelain`

## Validation evidence
- `build_prompt.py check T-GASA-36` exited 0 with `OK T-GASA-36: 17 claims, 6 questions` (P1).
- `git status --porcelain` lists only the three files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `build_prompt.py check T-GASA-36` printed `OK T-GASA-36: 17 claims, 6 questions` and exited 0 |
| 2. Topic section holds R2's lines, 3–8 questions, R4's line, no expected values (R3) | MET | Verified in `RESEARCH_T-GASA-36.md`: R2 header/Row/2-line paragraph, 6 numbered questions covering all 17 IDs without expected values, R4 `Sources to try first:` line, R5 petrol-only |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` outputs only the 3 authorized paths |

## Decisions the task did not specify
- Grouped the 17 claims into 6 numbered questions by gas and diagnostic context: CO severity bands (`W0188`–`W0191`), CO catalyst light-off/failure (`W0186`, `W0192`, `W0193`), CO2 diagnostic bands (`W0198`, `W0200`, `W0201`, `W0203`), O2 severity bands (`W0210`–`W0213`), O2 edge-of-light-off (`W0208`), and O2 no-combustion signature (`W0214`).

## Pre-existing changes preserved
- Working tree was clean (`git status --porcelain` empty) before First action; no pre-existing changes existed.

## Rollback
- Delete the three untracked files (`RESEARCH_T-GASA-36.md`, `progress_notes/T-GASA-36.md`, `results/RESULT_T-GASA-36.md`).

## Remaining risks or uncertainties
- None.
