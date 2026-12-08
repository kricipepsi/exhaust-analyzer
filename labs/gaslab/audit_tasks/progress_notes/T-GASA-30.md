# T-GASA-30 Progress Note

## Readiness challenge

- (a) Starting state matches task: `git status --porcelain` was clean before First action, all preconditions exist (`checked`), and `build_prompt.py build T-GASA-30` printed `wrote RESEARCH_T-GASA-30.md: 24 claims` (P0). Branch is `agy/T-GASA-30` per lane rule (`T-GASA-30.go.txt`).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-30` exits 1 reporting the TOPIC placeholder is still present and `## Topic: `, `Row: T-GASA-30`, numbered questions, `Sources to try first: `, and the 24 claim IDs are missing.
- (c) Independently derived decisive expected value compared with test: there are 24 claims in slice `T-GASA-30` (`W1438`–`W1523`), and with 3–8 numbered questions `build_prompt.py check T-GASA-30` will print `OK T-GASA-30: 24 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 specify the exact Topic section format, question grouping, source line, and petrol-only scope.
- (e) Teach-back: The deliverable is `RESEARCH_T-GASA-30.md` with the TOPIC placeholder replaced by the R2–R5 `## Topic:` section covering all 24 claims (`W1438`–`W1523`) in 3–8 quantity-grouped questions without stating expected values, plus `Sources to try first:`. Its decisive check is `build_prompt.py check T-GASA-30` printing `OK T-GASA-30: 24 claims, <N> questions` (exit 0) and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-30` (from `labs/gaslab/audit_tasks/wikiaudit`): exit 0, output `OK T-GASA-30: 24 claims, 6 questions` (P1 met).
- `git status --porcelain`: pending final check after writing progress note and RESULT.

## CODE REVIEW
- R1 Frame: template header and 24-claim table untouched; verified by `build_prompt.py check T-GASA-30`.
- R2 Topic section: `## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 1 of 5`, blank line, `Row: T-GASA-30 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-30_<date>.<tool>.md.`, and a 2-line petrol five-gas/OBD-II paragraph.
- R3 Questions: 6 numbered questions grouped by quantity (1: HC, 2: CO, 3: CO2/triangle, 4: O2, 5: NOx, 6: lambda), covering all 24 claim IDs (`W1438`–`W1523`), with no expected threshold values or estimates stated.
- R4 Sources: `Sources to try first:` lists Bosch Automotive Handbook, MOTOR/MOTOR Age five-gas articles, ASE L1 study guide, 1990–2010 petrol OEM workshop manuals, and analyser makers' application notes.
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-08T23:09:04Z | 2026-12-08T23:09:36Z | 0.54 | ABSENT |
