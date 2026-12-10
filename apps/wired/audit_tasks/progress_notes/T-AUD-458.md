# T-AUD-458 progress note

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-446` (HEAD 42d0628d); `git status --porcelain` lists only T-AUD-455/456/457 RULING/QUESTIONS/notes (parallel rows); frame printed P0 `wrote RULING_T-AUD-458.csv (25 facts) and QUESTIONS_T-AUD-458.csv (header only)`. Preconditions printed `checked`, no MISSING.
- (b) Data row, no code test. Step 1 (`dslice.py check`) refuses the freshly framed files for the intended reason (`FAIL QUESTIONS_T-AUD-458.csv: no question rows`, `FAIL TW0539: verdict '' not one of ...`), exit 1.
- (c) Decisive expected value: 25 rows (counted from the frame with csv.DictReader, indices 0-24), one verdict each; P1 = `OK T-AUD-458: 25 facts, ` + counts per verdict + `questions=N`, N <= 9 (R6).
- (d) No contradiction or missing decision: R1-R7 cover every choice. F1274-F1276, F1434, F1452-F1455, F1459 are LEGAL_LIMIT (tier A for CONFIRMED/CONTRADICTED, never DESIGN_PARAMETER); F1482, F1483 are PHYSICAL_CONSTANT (never DESIGN_PARAMETER).
- (e) Teach-back: give each of the 25 still-OPEN D14 facts a verdict backed by a search of both local corpora (or WIKI for a tool's own choice such as the illustrative payload values), and group the OPEN ones into at most 9 research questions. The decisive check is `dslice.py check T-AUD-458 ...` printing P1 with exit 0.

## Assumptions worked past
- W0045-W0051 (payload JSON example values, class TYPICAL_RANGE): ruled DESIGN_PARAMETER because the wiki line is an illustrative `GasLabPayload` example (R3 lists "an example"); no search was run for them (R2 exempts DESIGN_PARAMETER).
- W0065 (CO > 12 % sanity rail): the rail is the tool's gate, but the wiki justifies it as "chemically impossible", a claim about engines, so it is not DESIGN_PARAMETER (R3); ruled OPEN.
- W0077 (~1500 °C): sources give 1800 K only. A K-to-°C conversion is my own arithmetic, not a document statement (R3 last line), so OPEN, not PARTLY.
- TW0615/TW0641 (3500 rpm): L0012 gives a different test speed (2500 RPM) for the same off-idle trim check. A test speed choice does not make 3500 wrong, so PARTLY, not CONTRADICTED.
- VW0100 (Euro 3 2001-01-01): L0584 ties Euro 3 to 2001 for EOBD (year only, untiered); PARTLY. The 2000 dates in L0518/L0520 read as introduction (type approval), a different quantity, so not CONTRADICTED.
- Tooling: the Bash wrapper truncates very long commands and collapses `\\` to `\` in heredocs; the first fill wrote backspace characters into 8 `searches` cells. Those cells were rewritten with raw strings, and a control-character scan of every cell then printed `[]`. A throwaway script dir `C:/4DApp/recheck/t458` was created empty (the Write was refused by impl_guard) and removed at once.

## Rulings
| anchor | verdict | local_id | question |
|---|---|---|---|
| TW0539, TW0540, TW0541 | OPEN | - | Q01 EVAP leak size |
| TW0547 | PARTLY | L0715 (B), ~250 °C | - |
| TW0615, TW0641 | PARTLY | L0012 (C), 2500 rpm | - |
| VW0042, VW0127 | OPEN | - | Q02 VIN WMI / J853 |
| VW0100 | PARTLY | L0584 (untiered), 2001 | - |
| VW0101, VW0103, VW0104 | OPEN | - | Q03 EU dates |
| W0045-W0051 | DESIGN_PARAMETER | WIKI | - |
| W0054 | OPEN | - | Q04 misfire O2 |
| W0065 | OPEN | - | Q05 CO ceiling |
| W0076 | PARTLY | L0517 (untiered), 1800 K | - |
| W0077 | OPEN | - | Q06 thermal NO °C |
| W0081, W0082 | OPEN | - | Q07 air dilution |

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-458 C:/4DApp/external_research/backlog_20261210/D14_wiki_only.csv` printed `OK T-AUD-458: 25 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=7 OPEN=13, questions=7`, exit 0. The earlier failure (`FAIL QUESTIONS_T-AUD-458.csv: no question rows`, empty verdicts) is absent.
- Step 2: `git status --porcelain` listed only the four T-AUD-458 files and the RULING/QUESTIONS/note files of parallel rows T-AUD-459..461.

## CODE REVIEW
- No code changed. The CSVs were edited with Python `csv` only; frame columns and row order passed the step 1 frame check.
- Every quote was copied programmatically from the hit's `path:line` (PDF hits from `recheck/scratch/locallit/text/<sha8>.txt`); step 1 found each one verbatim.
- No CONFIRMED or CONTRADICTED verdict: no tier A-C petrol document states the value under the same condition (L0715 B and L0012 C state nearby or other-condition values).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, search, fill, verify | 2026-12-10T23:30:21Z | 2026-12-10T23:38:18Z | 7 | ABSENT |
