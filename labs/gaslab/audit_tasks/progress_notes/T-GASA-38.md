# Progress Note — T-GASA-38

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` in `wikiaudit` was clean, all preconditions checked, and `build_prompt.py build T-GASA-38` printed `wrote RESEARCH_T-GASA-38.md: 22 claims` (P0). Branch is `agy/T-GASA-38` per lane rules in `T-GASA-38.go.txt`.
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-38` exits 1 with `the TOPIC placeholder is still there`, `no '## Topic: ' line directly after the header`, `0 numbered questions in Topic, need >= 3`, `no 'Sources to try first: ' line in Topic`, `no 'Row: T-GASA-38' line in Topic`, and `22 claim ids named in no Topic line`.
- (c) Independently derived decisive expected value compared with test: `RESEARCH_T-GASA-38.md` has 22 claims (W0281–W0313); after replacing the placeholder with R2's Topic header, R3's 3–8 numbered questions covering all 22 claim IDs, and R4's `Sources to try first: ` line, `check T-GASA-38` must print `OK T-GASA-38: 22 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 and `T-GASA-38.go.txt` lane rules settle all choices.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-38.md` with its `TOPIC` placeholder replaced by the R2 topic header, 3–8 R3 numbered questions covering all 22 claim IDs without stating expected values, and the R4 `Sources to try first:` line, while leaving the template header and claims table untouched. Its decisive check is `build_prompt.py check T-GASA-38` printing `OK T-GASA-38: 22 claims, <N> questions` and exiting 0, plus `git status --porcelain` showing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane rules in `T-GASA-38.go.txt` override the dispatch header: branch is `agy/T-GASA-38` (not `audit-T-GASA-38`), no `git commit` is run, and `## Time` uses `2026-12-08T22:55:34Z` as start time.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-38` (from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-GASA-38: 22 claims, 6 questions`, exit 0 (P1 met).
- `git status --porcelain`: lists only the files in `### Files to touch ###` (`RESEARCH_T-GASA-38.md`, `progress_notes/T-GASA-38.md`, and `results/RESULT_T-GASA-38.md` once written).

## CODE REVIEW
- R1 Frame: template header and 22-row `## Claims` table (W0281–W0313) untouched; `check` confirmed exact match with build output.
- R2 Topic section: `## Topic: inter-gas grammar and validity gates (wiki 04), part 1 of 2`, blank line, `Row: T-GASA-38 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-38_<date>.<tool>.md.`, and a 2-line paragraph stating petrol five-gas / OBD-II (1990-2010), no emissions paper coverage, and workshop/OBD/analyser sources wanted.
- R3 Questions: 6 numbered questions (`1.`–`6.`) grouped by quantity/condition; all 22 claim IDs named in parentheses; no expected values or estimates stated.
- R4 Sources: `Sources to try first:` line names 7 petrol-appropriate sources (Bosch Automotive Handbook, MOTOR Age five-gas diagnostic articles, ASE L1 study guide, analyser makers' application notes, OEM workshop manuals for 1990-2010 petrol cars, SAE J1979 / J1930, EPA/CARB I/M manuals).
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-08T22:55:34Z | 2026-12-08T22:56:04Z | 0.51 | ABSENT |
