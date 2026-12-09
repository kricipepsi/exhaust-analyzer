# Result

## Status
completed

## Summary
Generated `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-281.md` via `build_prompt.py build T-AUD-281` (16 claims, `RK0092`–`RK0217`) and replaced the `TOPIC` placeholder with the R2–R5 Topic section containing 6 quantity-grouped questions covering all 16 claim IDs and 5 petrol-focused sources.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-281.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-281.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-281.md` (created)

## Commands executed
- `(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ"); git status --short --branch` + preconditions check
- `cd C:\4DApp\.agy\T-AUD-281\labs\gaslab\audit_tasks\wikiaudit; git status --porcelain; C:\4DApp\.venv\Scripts\python.exe -I research_prompts/build_prompt.py build T-AUD-281`
- `cd C:\4DApp\.agy\T-AUD-281\labs\gaslab\audit_tasks\wikiaudit; C:\4DApp\.venv\Scripts\python.exe -I research_prompts/build_prompt.py check T-AUD-281`

## Validation evidence
- `build_prompt.py build T-AUD-281`: exit 0, `wrote RESEARCH_T-AUD-281.md: 16 claims` (P0).
- `build_prompt.py check T-AUD-281`: exit 0, `OK T-AUD-281: 16 claims, 6 questions` (P1).
- `git status --porcelain`: shows only the three files in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-AUD-281` exited 0 with `OK T-AUD-281: 16 claims, 6 questions` (P1). |
| 2 | MET | Topic section holds R2's header, `Row:` line, 3-line paragraph, 6 numbered questions covering all 16 claim IDs with no expected values stated (R3), and R4's `Sources to try first:` line in petrol-only scope (R5). |
| 3 | MET | `git status --porcelain` lists only the three files in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 16 claims into 6 numbered questions by quantity/test: (1) coolant & ambient temperature thresholds (`RK0092`, `RK0093`, `RK0098`), (2) key-on IAT/ECT divergence & cranking RPM (`RK0096`, `RK0097`), (3) load & RPM operating regimes (`RK0094`, `RK0095`, `RK0099`–`RK0102`), (4) Mode $06 marginal pass margin (`RK0103`), (5) EVAP leak orifice diameters (`RK0128`, `RK0129`), and (6) narrowband O2 lambda cutoffs (`RK0215`, `RK0217`).
- Followed `T-AUD-281.go.txt` lane rules: worked in `C:\4DApp\.agy\T-AUD-281` on `agy/T-AUD-281`, made no commits, and omitted git branch/log paste.

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
Delete the three untracked files (`RESEARCH_T-AUD-281.md`, `progress_notes/T-AUD-281.md`, `RESULT_T-AUD-281.md`).

## Remaining risks or uncertainties
None.
