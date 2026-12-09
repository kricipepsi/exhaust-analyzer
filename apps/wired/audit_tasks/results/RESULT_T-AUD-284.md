# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-284.md` for the 25 open code-literal claims of slice T-AUD-284 (RK0359-RK0448, `apps/ui/ui_payload.py`) and replaced the TOPIC placeholder with the R2 Topic header/intro, 6 quantity-grouped petrol-only questions covering all 25 claim IDs (R3, R5), and the R4 `Sources to try first:` line.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-09T06:38:01Z | 2026-12-09T06:38:42Z | 0.7 | ABSENT |

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-284.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-284.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-284.md` (created)

## Commands executed
1. `Set-Location labs\gaslab\audit_tasks\wikiaudit ; git status --porcelain ; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-AUD-284` -> `wrote RESEARCH_T-AUD-284.md: 25 claims` (exit 0)
2. `Set-Location labs\gaslab\audit_tasks\wikiaudit ; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-284` (pre-edit baseline) -> exit 1 (`FAIL T-AUD-284: ...`)
3. `Set-Location labs\gaslab\audit_tasks\wikiaudit ; C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-284` (post-edit) -> `OK T-AUD-284: 25 claims, 6 questions` (exit 0)
4. `git status --porcelain` -> lists only the 3 files in `### Files to touch ###`

## Validation evidence
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-284` printed `OK T-AUD-284: 25 claims, 6 questions` and exited 0.
- Previous decisive failure (pre-edit `check T-AUD-284` exiting 1 with missing Topic/questions/sources/claim IDs) is absent.
- `git status --porcelain` shows only the three files in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-284` printed `OK T-AUD-284: 25 claims, 6 questions` and exited 0. |
| 2 | MET | `RESEARCH_T-AUD-284.md` Topic section holds R2's three lines, 6 numbered petrol-only questions covering all 25 claim IDs with no expected values stated, and R4's `Sources to try first:` line. |
| 3 | MET | `git status --porcelain` lists only `apps/wired/audit_tasks/progress_notes/T-AUD-284.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-284.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-284.md`. |

## Decisions the task did not specify
- Grouped the 25 claims into 6 questions: (1) five-gas and lambda analyser input bounds, (2) gas-delta HC and CO input bounds, (3) upstream narrowband/wideband O2 sensor input bounds, (4) OBD-II freeze-frame fuel trim and fuel level bounds, (5) OBD-II freeze-frame speed, ignition timing advance, and engine runtime bounds, and (6) Mode $06 margin percentage tooltip bounds.

## Pre-existing changes preserved
- None (`git status --porcelain` was clean before First action).

## Rollback
- Remove the three untracked files (`RESEARCH_T-AUD-284.md`, `progress_notes/T-AUD-284.md`, `results/RESULT_T-AUD-284.md`).

## Remaining risks or uncertainties
- None.
