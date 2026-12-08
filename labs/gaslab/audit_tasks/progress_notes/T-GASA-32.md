# T-GASA-32 Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, branch is `agy/T-GASA-32` (expected per `T-GASA-32.go.txt` lane rule), preconditions printed `checked`, and `build_prompt.py build T-GASA-32` printed `wrote RESEARCH_T-GASA-32.md: 24 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-32` exits 1 and fails because the TOPIC placeholder is still present, `## Topic: ` and `Row: T-GASA-32` and `Sources to try first: ` lines are missing, 0 numbered questions exist, and all 24 claim IDs (W1570..W1605) are unnamed in Topic.
- (c) Independently derived decisive expected value compared with test: `RESEARCH_T-GASA-32.md` contains 24 claims in `## Claims` (W1570..W1580, W1583..W1585, W1587, W1589, W1591..W1593, W1596, W1598..W1600, W1605); grouping them by quantity (CO, CO2, O2, NOx, HC, lambda) yields 6 questions (within 3..8), so `build_prompt.py check T-GASA-32` will print `OK T-GASA-32: 24 claims, 6 questions` and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the exact header, row line, paragraph, question grouping, sources line, and petrol-only scope; lane rules in `T-GASA-32.go.txt` resolve the worktree branch (`agy/T-GASA-32`) and no-commit policy.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-32.md`, formed by replacing the TOPIC placeholder in the generated frame with the R2-R5 Topic section covering all 24 DIAGNOSTIC_THRESHOLD claims grouped by quantity without stating expected values. Its decisive check is `build_prompt.py check T-GASA-32` printing `OK T-GASA-32: 24 claims, <N> questions` and exiting 0, plus `git status --porcelain` showing only the three authorized files.

## Assumptions worked past
- None.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-08T23:07:10Z | 2026-12-08T23:07:39Z | 0.5 | ABSENT |

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-32` (run from `labs/gaslab/audit_tasks/wikiaudit`): exited 0, output `OK T-GASA-32: 24 claims, 6 questions` (P1).
- `git status --porcelain`: shows only the three authorized files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and `## Claims` table untouched; `build_prompt.py check` verified exact match.
- R2 Topic section: `## Topic: fault rules of the GASLab ontology (gas_lab_ontology.yaml), part 3 of 5`, blank line, `Row: T-GASA-32 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-32_<date>.<tool>.md.`, and 3-line paragraph stating petrol 1990-2010 five-gas/OBD-II diagnostic trip thresholds and target sources.
- R3 Questions: 6 numbered questions (within 3-8) grouped by quantity (CO, CO2, O2, NOx, HC, lambda), naming all 24 claim IDs in parentheses, with no expected values or estimates.
- R4 Sources: `Sources to try first: ` line naming 5 fitting petrol workshop/OBD/analyser sources.
- R5 Scope: strictly petrol (spark-ignition) only.
