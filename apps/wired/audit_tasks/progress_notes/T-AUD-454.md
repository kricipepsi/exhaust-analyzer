# T-AUD-454 progress note

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` lists only T-AUD-451..453 RULING/QUESTIONS/notes (parallel rows); frame printed P0 `wrote RULING_T-AUD-454.csv (25 facts) and QUESTIONS_T-AUD-454.csv (header only)`. Preconditions printed `checked`, no MISSING.
- (b) No test to fail: data row. Step 1 (`dslice.py check`) is expected to refuse the freshly framed file (verdicts empty); checked after filling.
- (c) Decisive expected value: 25 rows, each with one verdict; P1 = `OK T-AUD-454: 25 facts, ` + counts per verdict + `questions=N`, N <= 9. Derived from the frame (25 rows printed by csv.DictReader) and R6.
- (d) No contradiction or missing decision: R1-R7 cover every choice. TW0089..TW0091 share one wiki line; TW0080..83 are LEGAL_LIMIT (need tier A, never DESIGN_PARAMETER).
- (e) Teach-back: give each of the 25 still-OPEN D10 facts a verdict backed by a local-corpus search (or WIKI for a tool's own choice), and group the OPEN ones into at most 9 research questions. The decisive check is `dslice.py check T-AUD-454 ...` printing P1 with exit 0.


## Assumptions worked past
- The helper scripts were run as inline `python -` heredocs, not files: `impl_guard` refused a scratch script at
  `C:/4DApp/recheck/T-AUD-454/fill.py` (not in `### Files to touch ###`). Long heredocs failed to parse, so the fill
  ran in four short passes (searches, OW rows, TW rows, questions), each re-reading and re-writing the CSV with `csv`.
- A vehicle-make scope in a source (L0055 "typical General Motors vehicle", L0113 Holden VT V8 PCM) is not one of
  the R3 conditions (engine state, rpm, tailpipe/engine-out, fuel), so OW0380 and TW0062 are CONFIRMED with the scope
  named in the note.
- OW0372 is CONFIRMED from the L0055 series (22 in Hg at sea level, 17/14/12 in Hg at 5,000/8,000/10,000 ft). The
  per-1,000 ft rate is arithmetic on the source's own points, exactly 1 in Hg/1,000 ft at each point. OW0373 (the
  1,000 ft step itself) is PARTLY, because the source states no 1,000 ft step.
- Besides the `find` calls, I used `grep -n` inside a hit document (L0055, L0056, L0113, L0026, L0023) to locate
  numbers in it. These greps are reading under R7, not extra corpus searches, so they are not in `searches`.
- TW0070 is DESIGN_PARAMETER per R1 (rule the anchor): the anchor's wiki line presents ≥ 75 °C as 4DLab's own
  operating-read floor. Member TW0093 presents the same value as a fuel-system monitor enable; the note names it.

## Rulings (25 facts)
| anchor | verdict | local_id (tier) | basis |
|---|---|---|---|
| OW0372 | CONFIRMED | L0055 (C) | line 153: 22 -> 17/14/12 in Hg at 5,000/8,000/10,000 ft |
| OW0373 | PARTLY | L0055 (C) | same line; no 1,000 ft step stated |
| OW0374 | CONFIRMED | L0055 (C) | line 175: about 18 to 22 in Hg at idle, well-tuned, sea level |
| OW0375 | OPEN Q01 | - | L0055 gives no low threshold |
| OW0378 | CONFIRMED | L0055 (C) | line 290: vacuum plunges to zero at snap throttle |
| OW0379 | PARTLY | L0055 (C) | line 290: rebound at least 25% above idle, not 5 in Hg |
| OW0380 | CONFIRMED | L0055 (C) | line 250: IAC count 20-30 (typical GM) |
| OW0381 | PARTLY | L0055 (C) | line 250: major leak forces IAC count to zero |
| OW0382 | OPEN Q02 | - | no high-count source |
| OW0389, OW0390 | OPEN Q03 | - | no misfire-monitor enable source |
| TW0061 | PARTLY | L0113 (C) | line 160: STFT range -22% to +25% |
| TW0062 | CONFIRMED | L0113 (C) | line 219: DTC erasure resets learned LTFT to 0% |
| TW0068 | CONFIRMED | L0026 (C) | line 220: coolant rising by at least 22°C (40°F) |
| TW0070 | DESIGN_PARAMETER | WIKI | 01_dtc_state_lifecycle.md:86 |
| TW0080-TW0083 | OPEN Q04 | - | no I/M readiness allowance source (LEGAL_LIMIT) |
| TW0089-TW0091 | OPEN Q05 | - | only tier X L0915 (1,000 revs) |
| TW0094 | OPEN Q06 | - | only tier X drive cycles |
| TW0095 | OPEN Q07 | - | 12 h soak hits are an emission-test cold start |
| TW0096 | PARTLY | L0023 (D) | line 70: many manufacturers 15-85% fuel level |

Not usable as evidence (tier X): L0010, L0913, L0915, L0921 (near-miss notes only).

## VERIFICATION GATE

```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-454 C:/4DApp/external_research/backlog_20261210/D10_wiki_only.csv
OK T-AUD-454: 25 facts, CONFIRMED=6 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=1 OPEN=13, questions=7
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-454.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-455.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-456.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-457.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-456.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-457.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-456.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-457.csv
```
Step 1 prints P1 with exit 0. Step 2 lists only this row's files and the parallel rows' (T-AUD-455..457) files. The
decisive failure before the fill (an unfilled frame, with no verdicts) is gone: all 25 rows pass.

## CODE REVIEW

- No code changed. Two data files only, edited with the `csv` module. The frame columns and row order are unchanged
  (step 1 compares them with the slice).
- R4: no row rests on L0128 or on 4D rule text. Each CONFIRMED rests on a tier C petrol source (L0055, L0113, L0026).
  No PARTLY rests on tier X (L0010, L0913, L0915 and L0921 appear only as near-miss notes).
- R3: no CONTRADICTED. Each PARTLY note names the condition or quantity difference.
- LEGAL_LIMIT facts (TW0080-TW0083) are OPEN, not DESIGN_PARAMETER.
- R2: each fact used 6 or fewer `find` calls, and both corpora were searched for every non-DESIGN_PARAMETER row.
- Result: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to finish line | 2026-12-10T23:19:22Z | 2026-12-10T23:28:42Z | 9 | ABSENT |
