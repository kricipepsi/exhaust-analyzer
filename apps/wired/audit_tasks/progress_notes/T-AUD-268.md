# T-AUD-268 — Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, preconditions reported `checked` with no `MISSING`, and `build_prompt.py build T-AUD-268` printed `wrote RESEARCH_T-AUD-268.md: 15 claims` (P0) on branch `agy/T-AUD-268` (expected per `T-AUD-268.go.txt`).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-268` exits 1 because the `TOPIC` placeholder is still present, `## Topic: ` and `Row: T-AUD-268` and `Sources to try first: ` are missing, 0 numbered questions exist (< 3), and all 15 claim ids (`GK0059`–`GK0184`) are unreferenced.
- (c) Independently derived decisive expected value compared with test: The table has 15 claims (`GK0059`, `GK0078`, `GK0079`, `GK0091`, `GK0094`, `GK0102`, `GK0105`, `GK0106`, `GK0107`, `GK0108`, `GK0111`, `GK0147`, `GK0157`, `GK0183`, `GK0184`); after replacing the placeholder with the Topic section containing 3–8 numbered questions covering all 15 ids, `check T-AUD-268` must print `OK T-AUD-268: 15 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 and `T-AUD-268.go.txt` specify every format and content requirement.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-268.md`, formed by running `build_prompt.py build T-AUD-268` and replacing only the `TOPIC` placeholder line with R2's Topic header, row/intro paragraph, 3–8 R3 questions covering all 15 claim ids without stating expected values, and R4's `Sources to try first: ` line. Its decisive check is `build_prompt.py check T-AUD-268` printing `OK T-AUD-268: 15 claims, <N> questions` and exiting 0, with `git status --porcelain` showing only the three files in `### Files to touch ###`.

## Assumptions worked past
- `T-AUD-268.go.txt` specifies running on worktree branch `agy/T-AUD-268` instead of `audit-T-AUD-268` and skipping git commit/branch/log paste in RESULT; followed per lane rules.

## VERIFICATION GATE
- Step 1 (`C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-268` from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-AUD-268: 15 claims, 6 questions`, exit `0`.
- Step 2 (`git status --porcelain`): shows only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table untouched; `build_prompt.py check T-AUD-268` verified exact match against build output.
- R2 Topic section: `## Topic: GASLab code thresholds (`resolution.py`, `rule_engine.py`)`, blank line, `Row: T-AUD-268 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-268_<date>.<tool>.md.`, and 3-line intro paragraph matching all required points.
- R3 Questions: 6 numbered questions (within 3–8), grouped by quantity (HC, CO, lambda, chemical lambda), naming all 15 claim ids (`GK0059`, `GK0078`, `GK0079`, `GK0091`, `GK0094`, `GK0102`, `GK0105`, `GK0106`, `GK0107`, `GK0108`, `GK0111`, `GK0147`, `GK0157`, `GK0183`, `GK0184`) without stating any expected values or estimates.
- R4 Sources: Single `Sources to try first: ` line naming Bosch Automotive Handbook, OEM workshop manuals (1990-2010 petrol cars), MOTOR / MOTOR Age, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.), and SAE J1979 / J1930.
- R5 Scope: Petrol only; no diesel, alcohol-fuel, or gas-fuel sources or questions.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-09T00:01:07Z | 2026-12-09T00:01:42Z | 0.6 | ABSENT |
