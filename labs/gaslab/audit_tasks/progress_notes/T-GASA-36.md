# Progress Note: T-GASA-36

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-GASA-36`, `git status --porcelain` was empty before First action, preconditions printed `checked`, and `build_prompt.py build T-GASA-36` printed `wrote RESEARCH_T-GASA-36.md: 17 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-36` exited 1 reporting the unreplaced TOPIC placeholder, missing `## Topic: ` / `Row: T-GASA-36` / `Sources to try first: ` lines, 0 questions, and 17 unreferenced claim IDs.
- (c) Independently derived decisive expected value compared with test: the slice has 17 claims (`W0186`, `W0188`–`W0193`, `W0198`, `W0200`–`W0201`, `W0203`, `W0208`, `W0210`–`W0214`); with 3–8 numbered questions, `check` must print `OK T-GASA-36: 17 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 and `build_prompt.py` specify every structural and content requirement.
- (e) Teach-back: The deliverable is `RESEARCH_T-GASA-36.md` with the TOPIC placeholder replaced by R2–R5's Topic section covering all 17 claim IDs without stating expected values, while preserving the template header and Claims table verbatim. Its decisive check is `build_prompt.py check T-GASA-36` printing `OK T-GASA-36: 17 claims, <N> questions` (exit 0) and `git status --porcelain` listing only the three authorized files.

## Assumptions worked past
- Lane override: working in worktree `C:\4DApp\.agy\T-GASA-36` on branch `agy/T-GASA-36` (no `git commit`/`checkout`/`push`, skip RESULT branch/log paste).

## VERIFICATION GATE
- Command: `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-36` (from `labs/gaslab/audit_tasks/wikiaudit`)
- Result: exit 0, output `OK T-GASA-36: 17 claims, 6 questions` (matches P1).
- Command: `git status --porcelain`
- Result: only `labs/gaslab/audit_tasks/progress_notes/T-GASA-36.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-36.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-36.md` (untracked, as expected since lane rules forbid committing).

## CODE REVIEW
- R1 Frame: template header and `## Claims` table untouched; `build_prompt.py check T-GASA-36` verifies byte-identical match against `header()` and `table('T-GASA-36')`.
- R2 Topic section: `## Topic: combustion foundations and the five-gas reference (wiki 00-03), part 2 of 3`, blank line, `Row: T-GASA-36 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-36_<date>.<tool>.md.`, and a 2-line paragraph stating these are diagnostic trip thresholds for a petrol five-gas and OBD-II tool (1990-2010), not stated in emissions research papers, requesting workshop/OBD/analyser sources.
- R3 Questions: 6 numbered questions (within 3-8), grouped by gas/condition (CO bands, CO cat thresholds, CO2 bands, O2 bands, O2 cat edge-of-light-off, O2 no-combustion), covering all 17 claim IDs (`W0186`, `W0188`–`W0193`, `W0198`, `W0200`–`W0201`, `W0203`, `W0208`, `W0210`–`W0214`) without stating expected values.
- R4 Sources: `Sources to try first: ` line names 6 fitting petrol/OBD/analyser sources.
- R5 Scope: petrol-only throughout.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| impl | 2026-12-08T23:05:19Z | 2026-12-08T23:05:46Z | 0.5 | ABSENT |
