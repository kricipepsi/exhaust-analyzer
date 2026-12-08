# T-GASA-37 — Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was empty before First action, branch is `agy/T-GASA-37` (expected per `T-GASA-37.go.txt` worktree lane rule), preconditions `checked` with no missing files, and `build_prompt.py build T-GASA-37` printed `wrote RESEARCH_T-GASA-37.md: 17 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-37` fails on the raw frame because the `TOPIC` placeholder is still present and the `## Topic: ` line, `Row: T-GASA-37` line, `>= 3` numbered questions covering all 17 claim IDs, and `Sources to try first: ` line have not been written yet.
- (c) Independently derived decisive expected value compared with test: The built table contains 17 claims (`W0224`, `W0227`, `W0230`, `W0232`, `W0233`, `W0235`, `W0236`, `W0237`, `W0239`, `W0240`, `W0241`, `W0244`, `W0245`, `W0246`, `W0260`, `W0261`, `W0262`); grouping them by gas/quantity (NOx, HC, CO, CO2, O2, lambda) gives 6 numbered questions (within R3's 3–8), so `build_prompt.py check T-GASA-37` is expected to print `OK T-GASA-37: 17 claims, 6 questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 specify the exact Topic heading, Row line, paragraph constraints, 3–8 grouped questions without stating expected values, `Sources to try first:` line, and petrol-only scope.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-37.md` with its `TOPIC` placeholder replaced by R2–R5's `## Topic` section covering all 17 claims (`W0224`–`W0262`) grouped by quantity into 3–8 questions without stating expected values. Its decisive check is `build_prompt.py check T-GASA-37` printing `OK T-GASA-37: 17 claims, <N> questions` (exit 0) and `git status --porcelain` showing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Worktree lane rule (`T-GASA-37.go.txt`): `git branch --show-current` prints `agy/T-GASA-37` instead of `audit-T-GASA-37`, and `git commit` / `git checkout` / `git switch` are skipped because Cowork promotes and commits the run.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-37` -> `OK T-GASA-37: 17 claims, 6 questions`, exit 0 (P1 met).
- `git status --porcelain` -> only the three files in `### Files to touch ###` (`labs/gaslab/audit_tasks/progress_notes/T-GASA-37.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-37.md`, `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-37.md`).

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table untouched; `build_prompt.py check T-GASA-37` confirmed exact match with build output.
- R2 Topic section: Exact heading `## Topic: combustion foundations and the five-gas reference (wiki 00-03), part 3 of 3`, blank line, `Row: T-GASA-37 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-37_<date>.<tool>.md.`, and a 2-line paragraph stating petrol five-gas and OBD-II (1990-2010), that emissions research papers do not state these thresholds, and that workshop manuals, OBD documents, and analyser makers' guides are wanted.
- R3 Questions: 6 numbered questions (within 3–8), grouped by gas/quantity (NOx, HC, CO, CO2, O2, lambda), naming all 17 claim IDs (`W0224`, `W0227`, `W0230`, `W0262`, `W0232`, `W0233`, `W0235`, `W0236`, `W0237`, `W0239`, `W0240`, `W0241`, `W0260`, `W0261`, `W0244`, `W0245`, `W0246`) in parentheses, with no expected values or estimates stated.
- R4 Sources: Single `Sources to try first: ` line naming Bosch Automotive Handbook, MOTOR / MOTOR Age, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), OEM workshop manuals (1990-2010 petrol), and EPA/CARB I/M manuals.
- R5 Scope: Petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-08T22:57:31Z | 2026-12-08T22:57:56Z | 0.4 | ABSENT |
