# T-GASA-40 progress note — threshold prompt atlas a 40

## Readiness

- (a) Starting state matches task: branch `agy/T-GASA-40` (expected per `T-GASA-40.go.txt` lane rule), `git status --porcelain` was empty before the build, preconditions printed `checked`, and First action printed `wrote RESEARCH_T-GASA-40.md: 24 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-40` exits 1 because `<!-- TOPIC: ... -->` is still in `RESEARCH_T-GASA-40.md` (no `## Topic: `, `Row: T-GASA-40`, `Sources to try first: `, 0 numbered questions, 24 uncovered claim IDs).
- (c) Independently derived decisive expected value compared with test: `RESEARCH_T-GASA-40.md` contains 24 claim rows (`W0408`–`W0421`, `W0424`–`W0432`, `W0434`), matching P0 (`24 claims`) and P1 (`OK T-GASA-40: 24 claims, <N> questions` with `3 <= N <= 8`).
- (d) No contradiction or missing decision prevents implementation: R1–R5 and `T-GASA-40.go.txt` fully specify the Topic section, question grouping, sources, and petrol-only scope.
- (e) Teach-back: I will replace the TOPIC placeholder in `RESEARCH_T-GASA-40.md` with the R2 header/row/paragraph, 3–8 numbered questions (R3) covering all 24 claims by quantity without stating expected values, and R4's `Sources to try first: ` line (petrol-only, R5). The decisive check is `build_prompt.py check T-GASA-40` printing `OK T-GASA-40: 24 claims, <N> questions` with exit 0, and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Branch is `agy/T-GASA-40` rather than `audit-T-GASA-40`, and no `git commit` is run, per `T-GASA-40.go.txt` lane rules.

## VERIFICATION GATE

| step | expected | observed |
|---|---|---|
| 1 | `OK T-GASA-40: 24 claims, <N> questions` (P1), exit 0 | `OK T-GASA-40: 24 claims, 7 questions`, exit 0 |
| 2 | only the three paths of `### Files to touch ###` (note, prompt, and RESULT once written) | `?? labs/gaslab/audit_tasks/progress_notes/T-GASA-40.md`, `?? labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-40.md` (before writing RESULT) |

Previous decisive failure absent: all 6 `FAIL T-GASA-40:` lines from the baseline check are gone.

## CODE REVIEW
- R1 Frame: template header and `## Claims` table untouched; `build_prompt.py check T-GASA-40` verified both against the build output.
- R2 Topic section: `## Topic: fault atlas part A (wiki 05), part 1 of 3`, blank line, `Row: T-GASA-40 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-40_<date>.<tool>.md.`, and a 3-line paragraph naming 1990-2010 petrol five-gas/OBD-II thresholds and workshop/OBD/analyser sources.
- R3 Questions: 7 numbered questions (`1.`–`7.`) grouping all 24 claims by quantity (CO, CO2, O2, HC, NOx, lambda, CO+O2 triangle sum), with claim IDs in parentheses and no expected values or estimates.
- R4 Sources: `Sources to try first: ` line names 5 fitting sources (Bosch Automotive Handbook, Snap-on / Sun and Bosch analyser notes, MOTOR / MOTOR Age articles, ASE L1 guides, OEM workshop manuals for 1990-2010 petrol cars).
- R5 Scope: petrol-only throughout.
- Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action -> edit -> verification | 2026-12-08T23:03:23Z | 2026-12-08T23:03:56Z | 0.6 | ABSENT (no context meter exposed) |
| Stop rule (40 min) not reached. | | | | |
