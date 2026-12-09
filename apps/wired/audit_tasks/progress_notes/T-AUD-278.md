# Progress Note — T-AUD-278

## Readiness Challenge
- (a) Starting state matches task: preconditions `checked` with no `MISSING` line, `git status --porcelain` was clean before First action, `build_prompt.py build T-AUD-278` printed `wrote RESEARCH_T-AUD-278.md: 19 claims` (P0), and current branch is `agy/T-AUD-278` (expected per `T-AUD-278.go.txt`).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-278` fails with 6 `FAIL T-AUD-278:` lines because the `<!-- TOPIC: ... -->` placeholder has not yet been replaced with the Topic section, Row line, numbered questions covering all 19 claims, and `Sources to try first:` line.
- (c) Independently derived decisive expected value compared with test: the generated table contains 19 claims (`RK0001`, `RK0002`, `RK0013`, `RK0020`, `RK0021`, `RK0023`, `RK0033`, `RK0034`, `RK0035`, `RK0036`, `RK0058`, `RK0059`, `RK0060`, `RK0061`, `RK0086`, `RK0172`, `RK0175`, `RK0177`, `RK0179`), so after replacing the placeholder with R2-R4, `check T-AUD-278` must print `OK T-AUD-278: 19 claims, <N> questions` (P1, with 3 <= N <= 8) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 and `T-AUD-278.go.txt` specify all requirements and lane overrides.
- (e) Teach-back: Replace the TOPIC placeholder in `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-278.md` with R2's header/row/context paragraph, 3-8 numbered petrol-only questions grouped by quantity covering all 19 claim IDs without stating expected values (R3, R5), and R4's `Sources to try first:` line. The decisive check `build_prompt.py check T-AUD-278` prints P1 and exits 0, and `git status --porcelain` lists only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `build_prompt.py check T-AUD-278`: `OK T-AUD-278: 19 claims, 5 questions` (exit 0; P1 met).
- `git status --porcelain`: lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table (19 rows, `RK0001`-`RK0179`) untouched from `build_prompt.py build T-AUD-278`.
- R2 Topic section: Exact `## Topic: OBDLab diagnostic thresholds and typical ranges` heading, blank line, `Row: T-AUD-278 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-278_<date>.<tool>.md.` line, and 3-line context paragraph (<= 5 lines).
- R3 Questions: 5 numbered questions (`1.`-`5.`), grouped by quantity (ECT, O2/lambda, VSS/RPM, VE%/MAP/trim, WOT/load), covering all 19 claim IDs, with zero expected values or estimates stated.
- R4 Sources: `Sources to try first: ` line naming Bosch Automotive Handbook, SAE J1979/J1930, OEM workshop manuals for 1990-2010 petrol cars, ASE L1 study guide, analyser makers' application notes (Bosch, Snap-on, AVL), and EPA/CARB I/M manuals.
- R5 Scope: Petrol-only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-09T00:18:54Z | 2026-12-09T00:19:23Z | 0.5 | ABSENT |
