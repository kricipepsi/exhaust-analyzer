# T-AUD-466 progress note

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only the files of T-AUD-463..465 (parallel rows); preconditions printed `checked`, no MISSING; frame printed P0 `wrote RULING_T-AUD-466.csv (25 facts) and QUESTIONS_T-AUD-466.csv (header only)`. Clone HEAD 0d576ae, C:/4DApp HEAD 5b890ee.
- (b) No test to fail first: this is a data row. Before filling, step 1 must refuse the empty verdict cells (checked below).
- (c) Expected decisive value: P1 `OK T-AUD-466: 25 facts, ` plus counts per verdict; all 25 facts are DIAGNOSTIC_THRESHOLD fault signatures that the wiki presents as true of engines, so DESIGN_PARAMETER is excluded for all; I expect mostly OPEN with some PARTLY.
- (d) No contradiction or missing decision: R1-R7 decide every choice.
- (e) Teach-back: fill verdict/evidence columns of 25 still-OPEN D22 facts from local-corpus searches (R2-R5) and group the OPEN ones into at most 9 research questions (R6). The decisive check is `dslice.py check T-AUD-466` printing P1 with exit 0.

## Assumptions worked past

- The `casesextra` case values (W0739-W0756) are phrased as fault signatures, not as worked examples of the tool, so they are not DESIGN_PARAMETER (R3).
- Healthy-engine or fleet values with no fault condition (the T-AUD-390 style near-misses such as L0929 Walker rows) do not "speak to this quantity under this condition" (R3 OPEN), so those facts are OPEN and the near-miss goes into `why_suspect`.
- L0514 (untiered DOE cold-start paper) reports HC up with exhaust-cam retard at cold fast idle but down at cold crank; the direction is mixed and the condition differs, so W0744 stays OPEN rather than PARTLY.
- A cause-list line that names the fault under a "high CO / rich" or "NOx increases" heading (Toyota course L0157, tier C) counts as "same direction" for PARTLY (R3); the fault name line or the NOx sentence is quoted.
- The Windows command line cut an 8 k-character heredoc; the fill ran as three smaller `csv`-module calls (no file written by the failed call: it stopped at a SyntaxError before any I/O). The impl_guard denied a throwaway script under `recheck/`, so no script file exists.
- Clone HEAD moved during the session (Cowork commits on the shared branch: 0d576ae -> dfff2acc); my commit sits on top.

## Search log (find calls per fact, all <= 6)

| facts | main regexes | delta regexes | decisive hit |
|---|---|---|---|
| W0667 | 2 | 2 | none (L0805 detergency, L0707/L0763 abbreviation lists) |
| W0668 | 2 | 1 | L0157:84-89 Toyota high-CO cause list (tier C); L0010 X, L0152 X |
| W0669 | 2 | 2 | L0157:85-89 rich-mixture cause list |
| cam W0698-W0733 (12) | 3 | 3 | none (L0514/L0689/L0774 exhaust-cam retard at cold start; L0035 cam vs ignition) |
| EGR W0739-W0742 | 3 | 3 | L0157:219-221 NOx increases on EGR malfunction; L0913 X |
| VVT W0744-W0749 | 2 | 2 | none decisive (L0514 untiered mixed direction; L0150, L0152, L0010 tier X) |
| EVAP W0755-W0756 | 2 | 2 | L0157:90 loaded EVAP, high-CO cause, two-speed idle test; L0010 X case 4 |

## VERIFICATION GATE

- Step 1: `timeout -k 5 120 $PY -I $DS check T-AUD-466 .../D22_wiki_only.csv` -> `OK T-AUD-466: 25 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=20, questions=7`, exit 0. Previous decisive failure (before fill: `FAIL QUESTIONS_T-AUD-466.csv: no question rows`, `FAIL W0667: verdict '' ...`, exit 1) is absent.
- Step 2: `git status --porcelain` -> my four files plus RULING/QUESTIONS/notes of T-AUD-467..469 (parallel rows, untouched).

## CODE REVIEW

- No code changed. Data review: 25 rows, row order and frame columns unchanged (only the 8 R1 columns written, via `csv.DictWriter` with the frame's field order). Every PARTLY rests on L0157 (tier C, petrol Toyota course, not X); OPEN rows have empty local_id/quote/source_value/fix_value; quotes copied verbatim from `D:/4DLab/library/various/plini3.txt` lines 89, 90, 221 (step 1 checked them). 7 questions <= 9, ids Q01..Q07 in order, every OPEN row has one. No CONFIRMED/CONTRADICTED/DESIGN_PARAMETER.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-10T23:49:32Z | 2026-12-10T23:56:25Z | 6.9 | ABSENT |
