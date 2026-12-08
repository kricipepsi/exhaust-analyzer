# Progress Note: T-GASA-44

## Readiness Challenge
- (a) Starting state matches task: `agy/T-GASA-44` branch checked out, `git status --porcelain` was clean before First action, all preconditions (`build_prompt.py`, `slices.csv`, `claims.csv`, `verdicts.csv`, `C:/4DApp/external_research/_template_header.md`) exist, and `build_prompt.py build T-GASA-44` printed `wrote RESEARCH_T-GASA-44.md: 22 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-44` would fail right now because the `<!-- TOPIC: ... -->` placeholder has not yet been replaced with the Topic section, numbered questions, and `Sources to try first:` line.
- (c) Independently derived decisive expected value compared with test: `RESEARCH_T-GASA-44.md` has 22 claim rows (`W0586`–`W0597`, `W0600`–`W0601`, `W0604`–`W0611`); `build_prompt.py check T-GASA-44` expects `OK T-GASA-44: 22 claims, <N> questions` (P1) with `<N>` between 3 and 8.
- (d) No contradiction or missing decision prevents implementation: R1–R5 specify the exact Topic section format, question count (3–8), grouping by quantity, claim ID naming, no expected values in questions, source list format, and petrol-only scope.
- (e) Teach-back: The deliverable is `RESEARCH_T-GASA-44.md` with its TOPIC placeholder replaced by the R2 Topic header/paragraph, 3–8 grouped numbered questions covering all 22 claim IDs without leaking expected values, and the R4 `Sources to try first:` line, while leaving the template header and `## Claims` table untouched. Its decisive check is `build_prompt.py check T-GASA-44` printing `OK T-GASA-44: 22 claims, <N> questions` and exiting 0, plus `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `build_prompt.py check T-GASA-44` exited 0 and printed `OK T-GASA-44: 22 claims, 6 questions` (P1).
- `git status --porcelain` lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and `## Claims` table (22 rows, `W0586`–`W0611`) preserved verbatim; verified by `build_prompt.py check T-GASA-44`.
- R2 Topic section: `## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 2 of 4`, blank line, `Row: T-GASA-44 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-44_<date>.<tool>.md.`, and a 3-line paragraph stating petrol five-gas/OBD-II (1990-2010) diagnostic trip thresholds and target sources.
- R3 Questions: 6 numbered questions grouped by quantity (HC, CO, CO2, O2, lambda, fuel trims), naming all 22 claim IDs in parentheses, without stating any expected value.
- R4 Sources: `Sources to try first:` line names 6 fitting workshop/OBD/analyser sources.
- R5 Scope: petrol only.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-08T23:29:37Z | 2026-12-08T23:30:04Z | 0.5 | ABSENT |
