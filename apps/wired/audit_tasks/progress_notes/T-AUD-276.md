# T-AUD-276 — Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, preconditions printed `checked`, branch is `agy/T-AUD-276` (expected per lane rule), and `build_prompt.py build T-AUD-276` printed `wrote RESEARCH_T-AUD-276.md: 15 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-276` exits 1 reporting the TOPIC placeholder is still present, `## Topic: ` / `Row: T-AUD-276` / `Sources to try first: ` lines are missing, 0 numbered questions, and all 15 claim IDs (`CK1462`-`CK1476`) are unnamed.
- (c) Independently derived decisive expected value compared with test: `check` verifies the template header and `## Claims` table are unchanged, `## Topic: `, `Row: T-AUD-276`, `Sources to try first: ` (>=20 chars), 3+ numbered questions, and all 15 claim IDs (`CK1462`-`CK1476`) are present, outputting `OK T-AUD-276: 15 claims, <N> questions` (P1) and exiting 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the Topic format, question bounds (3-8), grouping, and sources; `T-AUD-276.go.txt` lane rules resolve working-directory paths, branch `agy/T-AUD-276`, and skipping git commits.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-276.md` with the Topic placeholder replaced by a Topic section covering CK1462-CK1476 (COMLab `entries.yaml` rules of thumb, part 2 of 2) while leaving the header and claims table untouched. The decisive check is `build_prompt.py check T-AUD-276` printing `OK T-AUD-276: 15 claims, <N> questions` (exit 0) and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- None (R1-R5 and `T-AUD-276.go.txt` lane rules specify all choices).

## VERIFICATION GATE
- Step 1 (`C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-276` from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-AUD-276: 15 claims, 3 questions` (exit 0, matches P1).
- Step 2 (`git status --porcelain` from `labs/gaslab/audit_tasks/wikiaudit`): lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and `## Claims` table (CK1462-CK1476) preserved verbatim from `build_prompt.py build T-AUD-276`.
- R2 Topic section: `## Topic: rules of thumb in the COMLab case library (\`entries.yaml\`), part 2 of 2`, blank line, `Row: T-AUD-276 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-276_<date>.<tool>.md.`, and a 3-line paragraph describing the 1990-2010 petrol five-gas and OBD-II tool code literals, lack of primary source in code, and desired sources.
- R3 Questions: 3 numbered questions grouping CK1462-CK1476 by symptom condition (`poor_economy_fuel_odor_sound`, `engine_dies_or_stalls`, `visible_exhaust_smoke`), naming all 15 claim IDs in parentheses, without stating any expected value or estimate.
- R4 Sources: `Sources to try first: ` names Bosch Automotive Handbook, OEM workshop manuals and TSBs for 1990-2010 petrol cars, ASE A8/L1 study guides, MOTOR or MOTOR Age diagnostic articles, and analyser makers' application notes (Bosch, Snap-on, AVL).
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel sources or questions.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-09T00:16:59Z | 2026-12-09T00:17:26Z | 0.5 | ABSENT |
