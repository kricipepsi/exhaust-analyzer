# Progress Note: T-AUD-271

## Readiness Challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, branch is `agy/T-AUD-271` (expected per `T-AUD-271.go.txt`), preconditions printed `checked` with no `MISSING`, and `build_prompt.py build T-AUD-271` printed `wrote RESEARCH_T-AUD-271.md: 21 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-271` fails with exit 1 because the TOPIC placeholder is still present and the Topic section (`## Topic: `, `Row: T-AUD-271`, `>= 3` numbered questions covering all 21 claim IDs, `Sources to try first: `) has not been written yet.
- (c) Independently derived decisive expected value compared with test: 21 claims (`CK0039`–`CK0041`, `CK1436`–`CK1438`, `CK1440`–`CK1444`, `CK1480`–`CK1483`, `CK1485`–`CK1490`) grouped into 3–8 numbered questions (say 5 questions) should cause `check T-AUD-271` to print `OK T-AUD-271: 21 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 and `T-AUD-271.go.txt` specify all requirements unambiguously.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-271.md` with the TOPIC placeholder replaced by R2's topic lines, 3–8 numbered questions covering all 21 claim IDs without stating expected values (R3/R5), and R4's sources line, while keeping the header and claims table untouched (R1). Its decisive check is `build_prompt.py check T-AUD-271` printing `OK T-AUD-271: 21 claims, <N> questions` and exiting 0, plus `git status --porcelain` listing only the three authorized files.

## Assumptions worked past
- Lane rules in `T-AUD-271.go.txt` override the task header's branch/commit instructions: branch is `agy/T-AUD-271`, and no `git commit` is run.

## VERIFICATION GATE
- `build_prompt.py check T-AUD-271`: `OK T-AUD-271: 21 claims, 6 questions` (exit 0, P1).
- `git status --porcelain`: lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and 21-claim table untouched; verified by `build_prompt.py check T-AUD-271`.
- R2 Topic section: `## Topic: typical gas values of the COMLab case library (`entries.yaml`), part 1 of 4`, blank line, `Row: T-AUD-271 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-271_<date>.<tool>.md.`, and 1 four-line paragraph describing petrol five-gas/OBD-II tool literals and wanted sources.
- R3 Questions: 6 numbered questions grouping the 21 claims by quantity; all 21 claim IDs covered; no expected values or estimates stated in any question.
- R4 Sources: `Sources to try first: ...` names 7 fitting sources (Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR/MOTOR Age five-gas articles, analyser makers' application notes, SAE J1979/J1930, CarMD Vehicle Health Index, RepairPal).
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-09T00:07:18Z | 2026-12-09T00:07:43Z | 0.4 | ABSENT |
