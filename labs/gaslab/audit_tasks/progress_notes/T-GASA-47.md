# Progress Note: T-GASA-47

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, branch is `agy/T-GASA-47` (expected per lane rules; Cowork promotes into `audit-T-GASA-47`), all preconditions checked, and `build_prompt.py build T-GASA-47` printed `wrote RESEARCH_T-GASA-47.md: 25 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-47` exited 1 with 6 `FAIL T-GASA-47:` lines because the `<!-- TOPIC: ... -->` placeholder is still present and the R2–R4 Topic section has not been written yet.
- (c) Independently derived decisive expected value compared with test: 25 claim ids (W0697–W0708, W0710–W0722) grouped into 3–8 numbered questions will satisfy `check`, which will print `OK T-GASA-47: 25 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 and lane rules specify all content and constraints; no web access is needed to author the prompt.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-47.md` with the generated header and 25-claim table untouched and the TOPIC placeholder replaced by R2's topic/row/context lines, 3–8 R3 numbered questions covering all 25 claim ids by quantity without stating expected values, and R4's `Sources to try first:` line. Its decisive check is `build_prompt.py check T-GASA-47` printing `OK T-GASA-47: 25 claims, <N> questions` and exiting 0, with `git status --porcelain` showing only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-47` (from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-GASA-47: 25 claims, 7 questions` (exit 0).
- `git status --porcelain`: lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and 25-claim `## Claims` table left untouched (`build_prompt.py check` verifies exact match).
- R2 Topic section: `## Topic: fault atlas, valvetrain, EGR and combustion faults (wiki 06b), part 1 of 3`, blank line, `Row: T-GASA-47 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-47_<date>.<tool>.md.`, and a 3-line paragraph stating petrol five-gas/OBD-II (1990-2010), emissions papers do not state them, and workshop/OBD/analyser sources are wanted.
- R3 Questions: 7 numbered questions grouping all 25 claim ids (`W0697`–`W0708`, `W0710`–`W0722`) by quantity (HC, CO, CO2, O2, NOx, lambda, total fuel trim); no expected values or estimates stated.
- R4 Sources: `Sources to try first:` line names MOTOR/MOTOR Age five-gas articles, 1990-2010 petrol OEM workshop manuals, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and Bosch Automotive Handbook.
- R5 Scope: petrol-only throughout; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-08T23:35:32Z | 2026-12-08T23:36:03Z | 0.5 | ABSENT |
