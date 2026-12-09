# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-278.md` via `build_prompt.py build T-AUD-278` (19 claims, `RK0001`-`RK0179`) and replaced the `<!-- TOPIC: ... -->` placeholder with the Topic section per R1-R5 (5 numbered petrol-only questions grouped by quantity covering all 19 claim IDs, plus `Sources to try first:`).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-278.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-278.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-278.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-278` (in `labs/gaslab/audit_tasks/wikiaudit`)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-278` (baseline failure check before edit, then final verification after edit)
- `git status --porcelain`

## Validation evidence
- Before edit: `build_prompt.py check T-AUD-278` failed with 6 `FAIL T-AUD-278:` lines (placeholder present, missing Topic/Row/Sources lines, 0 questions, 19 unreferenced claim IDs).
- After edit: `build_prompt.py check T-AUD-278` printed `OK T-AUD-278: 19 claims, 5 questions` and exited 0.
- `git status --porcelain` lists only the three created files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `OK T-AUD-278: 19 claims, 5 questions`, exit 0 |
| 2. Topic section holds R2's three lines, 3-8 numbered questions, R4's line; no expected value stated (R3) | MET | Verified in `RESEARCH_T-AUD-278.md` (5 questions, no numeric answer values) |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` shows only `RESEARCH_T-AUD-278.md`, `T-AUD-278.md`, `RESULT_T-AUD-278.md` |

## Decisions the task did not specify
- Grouped the 19 claims into 5 questions by physical quantity/test: (1) ECT thresholds (`RK0001`, `RK0033`, `RK0034`, `RK0172`), (2) narrowband O2 & wideband lambda (`RK0013`, `RK0020`, `RK0021`, `RK0023`, `RK0086`), (3) VSS & RPM stalled-while-moving (`RK0035`, `RK0036`), (4) VE%, MAP & fuel-trim thresholds (`RK0058`, `RK0059`, `RK0060`, `RK0061`), and (5) WOT throttle & calculated engine load bands (`RK0002`, `RK0175`, `RK0177`, `RK0179`).

## Pre-existing changes preserved
- Working tree was clean (`git status --porcelain` empty) prior to `build_prompt.py build T-AUD-278`.

## Rollback
- Remove the three untracked files (`RESEARCH_T-AUD-278.md`, `T-AUD-278.md`, `RESULT_T-AUD-278.md`).

## Remaining risks or uncertainties
- None.
