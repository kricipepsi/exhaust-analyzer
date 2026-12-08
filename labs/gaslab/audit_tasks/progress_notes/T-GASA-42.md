# T-GASA-42 Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` is empty, preconditions printed `checked`, branch is `agy/T-GASA-42` (expected per `T-GASA-42.go.txt`).
- (b) Test fails for intended reason: `RESEARCH_T-GASA-42.md` does not exist yet, and after `build` will contain the `TOPIC` placeholder and 0 questions until the Topic section is written.
- (c) Independently derived decisive expected value: slice T-GASA-42 has 24 claims (W0461-W0548); P0 is `wrote RESEARCH_T-GASA-42.md: 24 claims` and P1 is `OK T-GASA-42: 24 claims, <N> questions` with 3 <= N <= 8.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the exact format and constraints; `T-GASA-42.go.txt` lane rules cleanly override git/branch instructions.
- (e) Teach-back: Generate `RESEARCH_T-GASA-42.md` with `build_prompt.py build T-GASA-42`, then replace the TOPIC placeholder with the R2 header/row/paragraph, 3-8 numbered questions (R3, R5) naming all 24 claim IDs without stating expected values, and the R4 `Sources to try first:` line. Decisive check: `build_prompt.py check T-GASA-42` exits 0 printing P1 and `git status --porcelain` lists only the three `### Files to touch ###` paths.

Assumptions worked past: none.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-42` (from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-GASA-42: 24 claims, 7 questions` (exit 0).
- `git status --porcelain`: lists only the three files of `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table (24 rows, W0461-W0548) untouched; `build_prompt.py check` verified exact match.
- R2 Topic section: Includes `## Topic: fault atlas part A (wiki 05), part 3 of 3`, blank line, `Row: T-GASA-42 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-42_<date>.<tool>.md.`, and a 3-line paragraph stating petrol five-gas/OBD-II 1990-2010 trip thresholds and desired sources.
- R3 Questions: 7 numbered questions (`1.` through `7.`) grouped by quantity (HC, CO, CO2, O2/NOx, lambda, O2 sensor voltage/switch rate/fuel trims, air-leak triangle sum). All 24 claim IDs named in parentheses; no expected values stated.
- R4 Sources: `Sources to try first:` line names Bosch Automotive Handbook, OEM workshop manuals (1990-2010 petrol), MOTOR/MOTOR Age, ASE L1 study guide, analyser makers' notes, SAE J1979/J1930, and EPA/CARB I/M manuals.
- R5 Scope: Petrol only.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-08T22:59:26Z | 2026-12-08T22:59:57Z | 0.5 | ABSENT |
