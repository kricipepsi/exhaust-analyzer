# T-GASA-39 — Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was empty before `First action`, branch is `agy/T-GASA-39` (expected per lane rules; Cowork promotes into `audit-T-GASA-39`), preconditions printed `checked` with no missing files, and `build_prompt.py build T-GASA-39` printed `wrote RESEARCH_T-GASA-39.md: 21 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-39` would fail before editing because the `<!-- TOPIC: ... -->` placeholder is still present and the Topic section (`## Topic: ...`, `Row: T-GASA-39`, 3–8 numbered questions naming all 21 claim IDs, `Sources to try first: ...`) has not been written yet.
- (c) Independently derived decisive expected value compared with test: there are 21 claims in the table (`W0314`–`W0315`, `W0317`–`W0319`, `W0321`–`W0326`, `W0342`–`W0351`), and `check T-GASA-39` expects `OK T-GASA-39: 21 claims, <N> questions` (P1) with `<N>` in 3..8 and all 21 claim IDs matched.
- (d) No contradiction or missing decision prevents implementation: R1–R5 and `build_prompt.py check` specify every required line, structure, and scope constraint.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-39.md` with the `<!-- TOPIC: ... -->` placeholder replaced by the R2–R4 Topic section covering all 21 claims in 3–8 petrol-only questions without stating expected values. Its decisive check is `build_prompt.py check T-GASA-39` printing `OK T-GASA-39: 21 claims, <N> questions` and exiting 0, plus `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane rules in `T-GASA-39.go.txt` override the task file's `C:/4DApp/repo/...` paths (mapped to the `C:\4DApp\.agy\T-GASA-39` worktree), `audit-T-GASA-39` branch check (`agy/T-GASA-39` expected), and git commit/branch paste instructions (no git commit/push/switch/checkout).
- The 2026-12-08 date in `Row: T-GASA-39 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-39_<date>.<tool>.md.` is taken verbatim from R2.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-39` (from `labs/gaslab/audit_tasks/wikiaudit`): exited 0, printed `OK T-GASA-39: 21 claims, 7 questions` (P1).
- `git status --porcelain`: pending final verification run after writing `RESULT_T-GASA-39.md`.

## CODE REVIEW
- Checked `RESEARCH_T-GASA-39.md`:
  - R1: Template header and `## Claims` table untouched; `build_prompt.py check` verified exact match with build output.
  - R2: Replaced `<!-- TOPIC: ... -->` with `## Topic: inter-gas grammar and validity gates (wiki 04), part 2 of 2`, blank line, `Row: T-GASA-39 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-39_<date>.<tool>.md.`, and a 2-sentence paragraph (<= 5 lines) stating petrol five-gas and OBD-II tool (1990-2010), emissions papers do not state them, and workshop manuals, OBD documents, and analyser makers' guides are wanted.
  - R3: 7 numbered questions (`1.`–`7.`), grouped by quantity/test, naming all 21 claim IDs (`W0314`–`W0315`, `W0317`–`W0319`, `W0321`–`W0326`, `W0342`–`W0351`) in parentheses, without stating expected values or estimates.
  - R4: `Sources to try first: ...` line names 7 fitting sources.
  - R5: Petrol-only throughout.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation + check | 2026-12-08T22:53:45Z | 2026-12-08T22:54:09Z | 0.4 | ABSENT |
