# Progress Note: T-AUD-277

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was empty, branch is `agy/T-AUD-277` (expected per `T-AUD-277.go.txt` worktree lane rule), preconditions `checked` with no `MISSING`, and `build_prompt.py build T-AUD-277` printed `wrote RESEARCH_T-AUD-277.md: 10 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-277` exits 1 because the TOPIC placeholder is still present, `## Topic: ` / `Row: T-AUD-277` / `Sources to try first: ` lines are absent, 0 numbered questions exist (< 3), and all 10 claim IDs are unreferenced.
- (c) Independently derived decisive expected value compared with test: `check()` in `build_prompt.py` requires the template header, no placeholder, exact claims table, `## Topic: ` start, >= 3 numbered questions, `Sources to try first: ` (>= 20 chars), `Row: T-AUD-277`, and all 10 claim IDs (`CK0024`–`CK1589`), printing `OK T-AUD-277: 10 claims, <N> questions` (P1) and exiting 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 fully specify the Topic section format, question count (3–8), source line (>= 3 sources), and petrol-only scope.
- (e) Teach-back: Replace the TOPIC placeholder in `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-277.md` with the R2 topic header/context, 3–8 grouped numbered questions covering all 10 claim IDs without stating expected values, and the R4 sources line. Decisive check: `build_prompt.py check T-AUD-277` prints `OK T-AUD-277: 10 claims, <N> questions` (exit 0) and `git status --porcelain` lists only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-277` (from `labs/gaslab/audit_tasks/wikiaudit`): exited 0, printed `OK T-AUD-277: 10 claims, 8 questions` (P1).
- Previous failure (`FAIL T-AUD-277: the TOPIC placeholder is still there`, missing lines/questions/IDs) is absent.

## CODE REVIEW
- Checked R1–R5 against `RESEARCH_T-AUD-277.md`:
  - R1: Template header and `## Claims` table untouched (`build_prompt.py check` verified exact match).
  - R2: `## Topic: COMLab analyser and input bounds (ingestion, power-loss analytics)`, blank line, `Row: T-AUD-277 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-277_<date>.<tool>.md.`, and 3-line summary paragraph present.
  - R3: 8 numbered questions (`1.`–`8.`), grouped by quantity, naming all 10 claim IDs (`CK0024`, `CK0045`, `CK0046`, `CK0151`, `CK0173`, `CK0180`, `CK0183`, `CK0185`, `CK0188`, `CK1589`) in parentheses without stating expected values.
  - R4: `Sources to try first:` line names SAE J1979 (ISO 15031-5), SAE J1930, ISO 3779, Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, ASE L1 study guide, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).
  - R5: Petrol-only scope maintained.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-09T00:20:51Z | 2026-12-09T00:21:26Z | 0.59 | ABSENT |
