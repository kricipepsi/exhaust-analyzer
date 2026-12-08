# Progress Note — T-GASA-51

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was empty before First action, `build_prompt.py build T-GASA-51` printed `wrote RESEARCH_T-GASA-51.md: 16 claims` (P0), and branch is `agy/T-GASA-51` (expected per lane rule).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-51` exits 1 because the TOPIC placeholder has not been replaced yet (0 numbered questions, missing `## Topic: `, `Row: T-GASA-51`, `Sources to try first: `, and all 16 claim IDs).
- (c) Independently derived decisive expected value compared with test: 16 claims in slice T-GASA-51 (`W0888`–`W0899`, `W0902`, `W0903`, `W0906`, `W0910`) grouped into 3–8 numbered questions; `build_prompt.py check T-GASA-51` must print `OK T-GASA-51: 16 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 specify the exact Topic header, row line, paragraph, question grouping/constraints, sources line, and petrol-only scope; lane rules override branch/commit/venv cleanly.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-51.md` with the TOPIC placeholder replaced by R2–R5's Topic section covering all 16 claims without stating expected values. Its decisive check is `build_prompt.py check T-GASA-51` printing P1 and exiting 0, alongside `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-51` (from `labs/gaslab/audit_tasks/wikiaudit`): exited 0, printed `OK T-GASA-51: 16 claims, 8 questions` (P1).
- `git status --porcelain`: lists only `labs/gaslab/audit_tasks/progress_notes/T-GASA-51.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-51.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-51.md`.

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table left unmodified; verified by `build_prompt.py check T-GASA-51`.
- R2 Topic section: Contains `## Topic: catalyst and post-catalyst logic (wiki 07), part 2 of 2`, blank line, `Row: T-GASA-51 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-51_<date>.<tool>.md.`, and a 2-line paragraph stating petrol five-gas/OBD-II (1990–2010) context and target sources.
- R3 Questions: 8 numbered questions (`1.`–`8.`), grouped by quantity/test (O2, CO, HC, CO2, lambda, simultaneous O2+CO, fuel trims, pre-cat O2 sensor voltage), naming all 16 claim IDs (`W0888`–`W0899`, `W0902`, `W0903`, `W0906`, `W0910`) in parentheses without stating any expected value or estimate.
- R4 Sources: `Sources to try first: ` names Bosch Automotive Handbook, OEM workshop manuals (1990–2010 petrol cars), MOTOR / MOTOR Age articles, ASE L1 study guide, and analyser makers' application notes.
- R5 Scope: Petrol-only throughout.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-08T23:39:38Z | 2026-12-08T23:40:03Z | 0.4 | ABSENT |
