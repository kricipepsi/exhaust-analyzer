# T-AUD-452 progress note

## Readiness
(a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` lists only T-AUD-446/450/451 row files; First action printed P0 `wrote RULING_T-AUD-452.csv (25 facts) and QUESTIONS_T-AUD-452.csv (header only)`; repo HEAD f311379ab73e7cfc7bf153a9b9d208af29aec74c. Preconditions printed `checked`, no MISSING.
(b) Step 1 fails for the intended reason before filling: `FAIL QUESTIONS_T-AUD-452.csv: no question rows` and 25 `FAIL OW####: verdict '' not one of [...]`, exit 1.
(c) Expected decisive value derived independently: 25 facts, all from OBDLab wiki profiles 12-24 (SI = slow idle, StI = stress idle columns); verdict counts must sum to 25 and questions=N with 1 <= N <= 9 when any OPEN exists. Step 1 must print `OK T-AUD-452: 25 facts, ...`.
(d) No contradiction or missing decision: R1-R7 decide every choice; no hard stop found.
(e) Teach-back: I fill verdict/evidence columns of the 25 D08 facts in RULING_T-AUD-452.csv from searches of the main and delta local corpora, and group the OPEN facts into at most 9 questions in QUESTIONS_T-AUD-452.csv. The decisive check is `dslice.py check T-AUD-452 ...` printing P1 and exit 0, with git status showing only my four files plus parallel rows' files.

## Assumptions worked past
- SI/StI in the wiki tables read as slow idle / stress idle (raised idle); the wiki legend is not cited by the task, so I take the frame's `condition` column as is.
- The "example" values (OW0291-OW0293, OW0304, OW0305, OW0330) are presented by the wiki as true of engines (a profile's PID reading), not as the tool's own choice, so R3 bars DESIGN_PARAMETER for them.
- PARTLY needs a `fix_value` (dslice.py check), so I rule PARTLY only when a non-X source states a value; a hit that gives only a direction (L0055: retarded cams give low vacuum) stays near-miss evidence on an OPEN row.
- Generic fuel-trim bands (L0951, L0025) are a different quantity from a fault-specific trim (R3 "a different quantity"), so the TFT, FPR, HPFP, seal and ring trim facts are OPEN, with those bands named in `why_suspect`.
- An inline heredoc longer than about 80 lines failed in the shell ("unexpected EOF while looking for matching `''"). impl_guard refused a throwaway script under `C:/4DApp/recheck/`, so I wrote the CSVs in three shorter `csv`-module runs (part A 11 rows, part B 14 rows, questions). No file outside the four paths was written.

## Rulings
| anchor | verdict | evidence |
|---|---|---|
| OW0291 (SI normal advance 10 deg BTDC) | PARTLY | L0056 line 27 (tier D): 0-12 deg base timing at idle, mechanically managed engines |
| OW0305 (SI normal MAP 30 kPa) | PARTLY | L0936 line 27 (untiered): good engine idle pressure 27 kPa at sea level |
| other 23 | OPEN | Q01 timing/knock (5), Q02 biased O2 TFT (2), Q03 idle MAP worn/valve timing (2), Q04 GDI valve carbon (4), Q05 FPR/HPFP unmetered fuel (5), Q06 valve seals/rings (5) |

Tiers were read with `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`: L0056 D, L0055 C, L0048 C, L0951 C, L0025 C, L0012 C, L0010 X, L0913 X, L0152 X, L0936 not in any file (untiered).

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-452 C:/4DApp/external_research/backlog_20261210/D08_wiki_only.csv` printed `OK T-AUD-452: 25 facts, CONFIRMED=0 PARTLY=2 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=23, questions=6` and exited 0. The earlier failure (`no question rows` and 25 empty-verdict FAIL lines) is gone.
- Step 2: `git status --porcelain` before the commit listed only `RULING_/QUESTIONS_T-AUD-452.csv`, this note, and the files of parallel rows T-AUD-451 and T-AUD-453.

## CODE REVIEW
- No code changed. Data review: the 2 quotes were checked verbatim by step 1. Each `searches` cell names the regexes that were run in both corpora (at most 3 regexes for each corpus, which is at most 6 `find` calls for each fact). The 6 questions each have a stand-alone claim of at least 40 characters, and each is used by at least one OPEN row. Row order and the frame columns are unchanged (the step 1 frame check passed).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + search + rule + verify | 2026-12-10T23:11:43Z | 2026-12-10T23:19:16Z | 7.6 | ABSENT |
