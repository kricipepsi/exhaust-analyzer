# T-GASA-41 — Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was empty before `build`, preconditions all exist (`checked`), branch is `agy/T-GASA-41` (per `T-GASA-41.go.txt`), and `build_prompt.py build T-GASA-41` printed `wrote RESEARCH_T-GASA-41.md: 24 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-41` exits 1 because the TOPIC placeholder is still present, `## Topic: ` and `Row: T-GASA-41` are missing, 0 numbered questions exist, `Sources to try first: ` is missing, and all 24 claim IDs are unreferenced.
- (c) Independently derived decisive expected value compared with test: 24 claims in `slices.csv` for `T-GASA-41` (W0435–W0457, W0460), and with 3–8 grouped questions covering all 24 IDs plus R2/R4 lines, `build_prompt.py check T-GASA-41` will print `OK T-GASA-41: 24 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 in the task spec specify every section, line order, grouping rule, and source rule.
- (e) Teach-back: The deliverable `RESEARCH_T-GASA-41.md` is a complete research prompt with the generated template header, a Topic section containing R2's metadata/intro, 3–8 quantity-grouped questions covering all 24 claim IDs without stating expected values, and R4's sources line, followed by the unmodified Claims table. Its decisive check `build_prompt.py check T-GASA-41` verifies the header and table are intact, all R2/R4 lines and >=3 numbered questions exist, and all 24 claim IDs appear in the Topic section.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-41` -> `OK T-GASA-41: 24 claims, 7 questions` (exit 0; P1 matched).
- `git status --porcelain` -> only the three files in `### Files to touch ###` (`RESEARCH_T-GASA-41.md`, `progress_notes/T-GASA-41.md`, `results/RESULT_T-GASA-41.md`).

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table untouched; verified by `build_prompt.py check T-GASA-41`.
- R2 Topic section: `## Topic: fault atlas part A (wiki 05), part 2 of 3`, blank line, `Row: T-GASA-41 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-41_<date>.<tool>.md.`, and a 2-line petrol five-gas / OBD-II (1990-2010) intro paragraph.
- R3 Questions: 7 numbered questions grouped by quantity (O2, lambda, triangle sum, NOx, HC, CO, CO2), naming all 24 claim IDs in parentheses, with no expected values or estimates stated.
- R4 Sources: Starts with `Sources to try first: ` and names 6 petrol/OBD/five-gas sources.
- R5 Scope: Petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| build + write + check | 2026-12-08T23:01:26Z | 2026-12-08T23:01:50Z | 0.4 | ABSENT |
