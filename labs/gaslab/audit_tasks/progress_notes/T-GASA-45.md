# Progress Note — T-GASA-45

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, branch is `agy/T-GASA-45` (expected per lane rules), preconditions `checked` with no missing files, and First action wrote `RESEARCH_T-GASA-45.md` with 22 claims (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-45` fails because the TOPIC placeholder is still present and the Topic section, Row line, 3+ questions, Sources line, and 22 claim IDs are not yet written.
- (c) Independently derived decisive expected value compared with test: 22 claims (W0612..W0633) grouped by quantity (HC, CO, lambda, O2, NOx) yields 5 numbered questions, so `check` should print `OK T-GASA-45: 22 claims, 5 questions` and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the exact Topic header, Row line, paragraph constraints, question grouping, Sources line, and petrol-only scope.
- (e) Teach-back: The deliverable is `RESEARCH_T-GASA-45.md` containing the generated template header and 22-claim table with the Topic placeholder replaced by the R2-R5 Topic section, questions, and sources. Its decisive check is `build_prompt.py check T-GASA-45` printing `OK T-GASA-45: 22 claims, 5 questions` with exit 0 and `git status --porcelain` showing only the three authorized files.

## Assumptions worked past
- Lane rules in `T-GASA-45.go.txt` override the task file's `audit-T-GASA-45` branch check, `git commit` requirement, and RESULT git branch/log paste (`agy/T-GASA-45` is expected and Cowork commits on promotion).

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-45` (from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-GASA-45: 22 claims, 5 questions` (exit 0).
- `git status --porcelain`: only the three files in `### Files to touch ###` (`labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-45.md`, `labs/gaslab/audit_tasks/progress_notes/T-GASA-45.md`, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-45.md`).

## CODE REVIEW
- R1 Frame: template header and 22-claim table untouched; verified by `build_prompt.py check T-GASA-45`.
- R2 Topic section: `## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 3 of 4`, blank line, `Row: T-GASA-45 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-45_<date>.<tool>.md.`, and a 2-sentence (<= 5 lines) paragraph explaining petrol five-gas/OBD-II (1990-2010) diagnostic trip thresholds and workshop/OBD/analyser sources.
- R3 Questions: 5 numbered questions (`1.`..`5.`) grouped by quantity (HC, CO, lambda, O2, NOx), naming all 22 claim IDs (W0612-W0633) in parentheses without stating expected values or estimates.
- R4 Sources: `Sources to try first: ` naming 5 petrol workshop/OBD/analyser sources.
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
phase | start | end | minutes | context at end
impl | 2026-12-08T23:27:39Z | 2026-12-08T23:28:10Z | 0.5 | ABSENT
