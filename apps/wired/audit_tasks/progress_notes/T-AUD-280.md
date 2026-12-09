# Progress Note: T-AUD-280

## Readiness challenge
- **(a) Starting state matches task:** `git branch --show-current` is `agy/T-AUD-280` (expected in this worktree per `T-AUD-280.go.txt`); preconditions printed `checked`; `git status --porcelain` was empty before First action; First action printed `wrote RESEARCH_T-AUD-280.md: 25 claims` (P0).
- **(b) Test fails for intended reason:** `build_prompt.py check T-AUD-280` exits 1 with 6 `FAIL T-AUD-280` lines because `<!-- TOPIC: ... -->` has not yet been replaced.
- **(c) Independently derived decisive expected value compared with test:** `RESEARCH_T-AUD-280.md` contains 25 claims (`RK0015`–`RK0208`); replacing the placeholder with R2's lines, 3–8 numbered questions naming all 25 claim IDs, and R4's `Sources to try first: ` line will make `check T-AUD-280` print `OK T-AUD-280: 25 claims, <N> questions` (P1) and exit 0.
- **(d) No contradiction or missing decision prevents implementation:** R1–R5 specify every requirement; `T-AUD-280.go.txt` resolves worktree branch and no-commit rules.
- **(e) Teach-back:** The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-280.md` with its Topic placeholder replaced by the R2–R5 Topic section grouping all 25 claims into 3–8 plain questions without stating expected values. The decisive check is `build_prompt.py check T-AUD-280` printing `OK T-AUD-280: 25 claims, <N> questions` (exit 0) and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Worktree branch is `agy/T-AUD-280` (instead of `audit-T-AUD-280`), and no `git commit` or git branch/log paste is performed per `T-AUD-280.go.txt`.

## VERIFICATION GATE
- `build_prompt.py check T-AUD-280`: `OK T-AUD-280: 25 claims, 8 questions` (exit 0, P1 met).
- `git status --porcelain`: only the three files in `### Files to touch ###` (`labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-280.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-280.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-280.md`).

## CODE REVIEW
- Frame and Claims table untouched (verified by `build_prompt.py check T-AUD-280` comparing against template header and `slices.csv` / registers).
- R2: `## Topic: OBDLab sensor and PID bounds (\`physical_sensor_bounds.json\`, payload)`, blank line, `Row: T-AUD-280 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-280_<date>.<tool>.md.`, and 4-line summary paragraph matching R2.
- R3: 8 numbered questions (`1.`–`8.`) grouped by quantity/sensor, naming all 25 claim IDs (`RK0015`–`RK0208`) in parentheses, with no expected values or estimates stated.
- R4: `Sources to try first: ` line naming 5 fitting sources (SAE J1979 / ISO 15031-5, SAE J1930, Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, ASE L1 study guide).
- R5: Petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-09T06:28:46Z | 2026-12-09T06:29:21Z | 0.58 | ABSENT |
