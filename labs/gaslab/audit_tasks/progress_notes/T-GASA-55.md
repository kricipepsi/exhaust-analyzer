# T-GASA-55 Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was empty before `build_prompt.py build T-GASA-55` printed `wrote RESEARCH_T-GASA-55.md: 17 claims` (P0). Working in worktree `C:\4DApp\.agy\T-GASA-55` on branch `agy/T-GASA-55` per lane rules.
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-55` exited 1 reporting the TOPIC placeholder is still present, no `## Topic: ` line, 0 numbered questions, no `Sources to try first: ` line, no `Row: T-GASA-55` line, and all 17 claim ids unnamed.
- (c) Independently derived decisive expected value compared with test: 17 claims (`W1092, W1093, W1095, W1096, W1115, W1237, W1238, W1239, W1242, W1243, W1252, W1253, W1304, W1311, W1320, W1326, W1341`) grouped into 6 numbered questions (within 3-8), so `check T-GASA-55` will print `OK T-GASA-55: 17 claims, 6 questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 and lane rules specify every requirement.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-55.md` with the TOPIC placeholder replaced by R2's topic lines, 3-8 quantity-grouped questions naming all 17 claim IDs without stating expected values (R3), and a petrol-only `Sources to try first: ` line (R4, R5), leaving the template header and claims table untouched (R1). Its decisive check is `build_prompt.py check T-GASA-55` printing `OK T-GASA-55: 17 claims, <n> questions` and exiting 0, plus `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane rules override the task's `audit-T-GASA-55` branch and commit/log instructions: work stays in `C:\4DApp\.agy\T-GASA-55` on `agy/T-GASA-55` with no `git commit`, `git push`, `git switch`, or `git checkout`.

## VERIFICATION GATE
- Step 1: `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-55` -> `OK T-GASA-55: 17 claims, 6 questions` (exit 0, matches P1).
- Step 2: `git status --porcelain` -> only the paths of `### Files to touch ###` (`labs/gaslab/audit_tasks/progress_notes/T-GASA-55.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-55.md`, `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-55.md`).

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table left untouched; verified by `build_prompt.py check T-GASA-55`.
- R2 Topic section: `## Topic: the gas vocabulary (`docs/GAS_VOCABULARY.md`) and the sources appendix (wiki 11)`, blank line, `Row: T-GASA-55 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-55_<date>.<tool>.md.`, and 1-paragraph (3-sentence) petrol/OBD-II/source-type description.
- R3 Questions: 6 numbered questions (`1.`-`6.`) grouped by quantity (NOx, lambda, CO, CO2, diagnostic triangle, HC); all 17 claim IDs named in parentheses; no expected values or estimates stated.
- R4 Sources: `Sources to try first: ` names 6 fitting petrol/OBD/analyser sources.
- R5 Scope: Petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-08T23:45:11Z | 2026-12-08T23:45:39Z | 0.5 | ABSENT |
