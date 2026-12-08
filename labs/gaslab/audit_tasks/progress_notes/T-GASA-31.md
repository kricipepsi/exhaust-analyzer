# Progress Note — T-GASA-31

## Readiness challenge
(a) Starting state matches task: `git status --porcelain` was clean before First action, `Preconditions` printed `checked`, branch is `agy/T-GASA-31` (expected per lane rule), and `build_prompt.py build T-GASA-31` printed `wrote RESEARCH_T-GASA-31.md: 24 claims` (P0).
(b) Test fails for intended reason: `build_prompt.py check T-GASA-31` fails with 6 `FAIL T-GASA-31` lines because the `<!-- TOPIC: ... -->` placeholder has not yet been replaced with the `## Topic:` section, `Row: T-GASA-31` line, numbered questions covering all 24 claim IDs, and `Sources to try first:` line.
(c) Independently derived decisive expected value compared with test: there are 24 claims in slice T-GASA-31 (`W1528`, `W1542`–`W1553`, `W1555`–`W1559`, `W1563`–`W1567`, `W1569`), and grouping by gas/quantity (HC, CO, CO2, O2, NOx, lambda) yields 6 numbered questions; `build_prompt.py check T-GASA-31` checks `>= 3` questions and all 24 claim IDs present, expecting `OK T-GASA-31: 24 claims, 6 questions` (P1) and exit code 0.
(d) No contradiction or missing decision prevents implementation: R1–R5 specify the exact Topic header, Row line, 5-line max context paragraph, 3–8 numbered questions grouped by quantity without stating expected values, `Sources to try first:` line, and petrol-only scope.
(e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-31.md`, consisting of the generated template header, a Topic section following R2–R5, and the untouched 24-claim table. Its decisive check is `build_prompt.py check T-GASA-31` printing `OK T-GASA-31: 24 claims, <N> questions` with exit code 0 and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane rule overrides: working directory is `C:\4DApp\.agy\T-GASA-31` on branch `agy/T-GASA-31`; no `git commit` or branch commands are run, and RESULT omits git branch/log paste.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-31` -> `OK T-GASA-31: 24 claims, 6 questions` (exit code 0, P1 met).
- `git status --porcelain` -> only the three files listed in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and 24-claim table untouched; verified by `build_prompt.py check T-GASA-31`.
- R2 Topic section: `## Topic: fault rules of the GASLab ontology (`gas_lab_ontology.yaml`), part 2 of 5`, blank line, `Row: T-GASA-31 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-31_<date>.<tool>.md.`, and 2-line context paragraph.
- R3 Questions: 6 numbered questions grouped by gas/quantity (HC, CO, CO2, O2, NOx, lambda), covering all 24 claim IDs with no expected values stated.
- R4 Sources: `Sources to try first:` line names Bosch Automotive Handbook, OEM workshop manuals for 1990-2010 petrol cars, MOTOR/MOTOR Age, ASE L1 study guide, analyser makers' application notes, and EPA/CARB I/M manuals.
- R5 Scope: petrol only.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement | 2026-12-08T22:51:50Z | 2026-12-08T22:52:17Z | 0.45 | ABSENT
