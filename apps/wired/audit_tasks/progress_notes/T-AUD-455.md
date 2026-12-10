# T-AUD-455 progress note

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-446` (HEAD d2a68657); `git status --porcelain` lists only T-AUD-451/453/454 RULING/QUESTIONS/notes (parallel rows); frame printed P0 `wrote RULING_T-AUD-455.csv (25 facts) and QUESTIONS_T-AUD-455.csv (header only)`. Preconditions printed `checked`, no MISSING.
- (b) Data row, no code test. Step 1 (`dslice.py check`) refuses the freshly framed files for the intended reason (`FAIL QUESTIONS_T-AUD-455.csv: no question rows`, `FAIL TW0107: verdict '' not one of ...`), exit 1.
- (c) Decisive expected value: 25 rows (counted from the frame with csv.DictReader), one verdict each; P1 = `OK T-AUD-455: 25 facts, ` + counts per verdict + `questions=N`, N <= 9 (R6).
- (d) No contradiction or missing decision: R1-R7 cover every choice. F1174 and F1194 are PHYSICAL_CONSTANT and F1200, F1210 are LEGAL_LIMIT (never DESIGN_PARAMETER; LEGAL_LIMIT needs tier A).
- (e) Teach-back: give each of the 25 still-OPEN D11 facts a verdict backed by a search of both local corpora (or WIKI for a tool's own choice), and group the OPEN ones into at most 9 research questions. The decisive check is `dslice.py check T-AUD-455 ...` printing P1 with exit 0.

## Assumptions worked past
- DESIGN_PARAMETER only where the wiki line itself shows a tool gate or an example: TW0136 (`engine_rpm == 0` in the
  `ff_iat_ect_biased` rule line), TW0172 (`throttle_pos_pct < 80%`, a TFT validity gate), TW0189 (8 % OSC margin, an
  example), TW0196 (4000 rpm stress idle, an example snapshot speed in a caveat).
- TW0137 (-10° `ff_timing_retard_severe`) ruled OPEN, not DESIGN_PARAMETER: member 06_ignition_misfire.md:46 presents
  it as a fault signature (persistent knock, retarded cam phaser, enrichment fault), which R3 excludes.
- TW0252 (P0116 "e.g. 17°C") ruled OPEN, not DESIGN_PARAMETER: the wiki presents it as an OEM calibration value, true
  of engines, though it says "e.g.".
- TW0130 (near-0 % trims with misfire DTC) ruled PARTLY on L0951 (near-0 % trims for a healthy mixture): the value
  agrees, the misfire condition is absent from the source.
- TW0301 (1 Hz MIL flash, LEGAL_LIMIT) ruled PARTLY on L0033 (tier C trade): R3 allows PARTLY on a lower tier; it
  cannot be CONFIRMED without tier A.
- The tier helper `C:/4DApp/recheck/t455/s.sh` (a wrapper that runs `$CG find` in both corpora and tags each hit with
  its tier from `source_tiers/`) was written under `recheck/` with a Bash heredoc before `impl_guard` refused a second
  helper file there. It changes no evidence; it is outside the repo and can be deleted. The CSVs were then filled by
  Python scripts piped on stdin (csv module), in four stages, because the shell wrapper truncates long heredocs.
- The shared branch moved during the session (other rows committed T-AUD-451/453/454); my baseline HEAD was d2a68657.

## Rulings (summary)
| anchor | verdict | local_id | question |
|---|---|---|---|
| TW0107 | OPEN | | Q01 |
| TW0109 | OPEN | | Q01 |
| TW0115 | OPEN | | Q02 |
| TW0117 | OPEN | | Q02 |
| TW0129 | PARTLY | L0862 (B) | |
| TW0130 | PARTLY | L0951 (C) | |
| TW0136 | DESIGN_PARAMETER | WIKI | |
| TW0137 | OPEN | | Q03 |
| TW0159 | PARTLY | L0951 (C) | |
| TW0163 | CONFIRMED | L0026 (C) | |
| TW0167 | PARTLY | L0023 (D) | |
| TW0172 | DESIGN_PARAMETER | WIKI | |
| TW0189 | DESIGN_PARAMETER | WIKI | |
| TW0191 | OPEN | | Q04 |
| TW0196 | DESIGN_PARAMETER | WIKI | |
| TW0234 | PARTLY | L0023 (D) | |
| TW0239 | OPEN | | Q05 |
| TW0240 | OPEN | | Q05 |
| TW0248 | OPEN | | Q06 |
| TW0252 | OPEN | | Q06 |
| TW0293 | OPEN | | Q03 |
| TW0300 | OPEN | | Q07 |
| TW0301 | PARTLY | L0033 (C) | |
| TW0304 | OPEN | | Q07 |
| TW0305 | OPEN | | Q07 |

Every find call: at most 3 regexes per fact, each run in both corpora (at most 6 find calls per fact, R2). The
regexes are in each row's `searches` cell.

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-455 C:/4DApp/external_research/backlog_20261210/D11_wiki_only.csv`
  printed `OK T-AUD-455: 25 facts, CONFIRMED=1 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=4 OPEN=14, questions=7`, exit 0.
  The previous decisive failure (`FAIL QUESTIONS_T-AUD-455.csv: no question rows`, `verdict ''` rows) is absent.
- Step 2: `git status --porcelain` listed only the four T-AUD-455 files and the RULING/QUESTIONS/notes of parallel rows
  T-AUD-456..458.

## CODE REVIEW
- No code changed. Data review: each CONFIRMED/PARTLY quote was copied by Python from the cited `path:line`
  (`.pdf` L0862 from `text/f43bb411.txt:115`) and step 1 matched it verbatim; tiers were read with the csv module from
  `source_tiers/TIERS_T-AUD-*.csv` (L0026 C, L0862 B, L0951 C, L0023 D, L0033 C). No tier X document and no L0128 or
  4D rule text is evidence. Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to step 1 OK | 2026-12-10T23:20:45Z | 2026-12-10T23:32:22Z | 11 | ABSENT |
