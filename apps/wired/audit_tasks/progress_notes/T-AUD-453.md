# T-AUD-453 progress note

## Readiness
(a) Starting state: branch `audit-T-AUD-446` (HEAD a6c64de5194408838cd82ed76d661f7483a5565a); preconditions printed `checked`, no MISSING; `git status --porcelain` listed only the RULING_/QUESTIONS_ files and notes of T-AUD-450..452; frame printed P0 `wrote RULING_T-AUD-453.csv (25 facts) and QUESTIONS_T-AUD-453.csv (header only)`.
(b) Test fails for intended reason: before the fill, `dslice.py check T-AUD-453 ...` exited 1 with `FAIL QUESTIONS_T-AUD-453.csv: no question rows` and `FAIL OW0xxx: verdict '' not one of [...]` for every row.
(c) Decisive expected value: 25 facts, one verdict each. Derived from my rulings before the fill: CONFIRMED 4, PARTLY 10, CONTRADICTED 0, DESIGN_PARAMETER 0, OPEN 11, questions 8. Step 1 must print the same counts.
(d) No contradiction prevents work; R1-R7 decide each choice.
(e) Teach-back: fill the verdict/evidence columns of RULING_T-AUD-453.csv for the 25 still-OPEN D09 facts from local-corpus searches only, and group the 11 OPEN facts into ≤ 9 self-contained research questions in QUESTIONS_T-AUD-453.csv. The decisive check is `dslice.py check T-AUD-453 ...` printing `OK T-AUD-453: 25 facts, ...` with exit 0.

## Assumptions worked past
- Unit conversion inHg vacuum ↔ kPa MAP. L0055 (tier C, Underhood Service) gives idle vacuum as "about 18” to 22” Hg" at sea level and atmosphere as 29.92” Hg. I converted with sea-level baro 101 kPa (L0936) = 29.9 inHg: 18-22 inHg vacuum ≈ 40-27 kPa MAP. On that basis OW0331 (27-40 kPa) is CONFIRMED, and OW0338/OW0364 (30-35, 25-35 kPa) are PARTLY. A reviewer who rejects the conversion can move OW0331 to PARTLY without other rework. (The tier-X compilations L0913/L0915 state the same pair literally: "18 in. Hg vacuum (40.4 kPa absolute pressure)".)
- L0055 lists low idle vacuum causes (retarded timing or cam, EGR sticking open) with no number. I ruled the MAP fault-band facts that agree in direction (OW0337 EGR open 50 kPa, OW0366 35-50 kPa, OW0367 10-17 inHg) PARTLY on it; the facts that need a number for a leak/restriction band (OW0368 > 50 kPa, OW0369 < 10 inHg) stay OPEN.
- Quotes on long one-line paragraphs (L0936, L0737, L0943) are an exact substring (one or more whole sentences) of the cited line; step 1 checks substring match after whitespace collapse.
- OW0360/OW0361 (burn line < 0.75 ms / > 2 ms): L0033 gives the same numbers, with lean / rich as cause. The wiki adds other causes (low compression, plug lead resistance, fouled plug, short). The value and quantity match, so CONFIRMED, with the cause difference named in `note`.
- OW0363 (healthy coil ≥ 3 oscillations): L0033 says a good coil shows "at least two and preferably three or more"; the source's minimum is 2, so PARTLY with fix_value ≥ 2 (preferably ≥ 3).
- No DESIGN_PARAMETER: every wiki line in this slice presents its value as true of engines (a typical PID value, a fault signature or a scope reading), not as a tool choice.

## Rulings (summary)
| verdict | anchors | source |
|---|---|---|
| CONFIRMED | OW0331 | L0055 (C), 18-22 inHg idle vacuum = about 27-40 kPa |
| CONFIRMED | OW0360, OW0361, OW0362 | L0033 (C), burn line 0.75 ms / 2 ms, coil oscillations |
| PARTLY | OW0337, OW0338, OW0364, OW0366, OW0367 | L0055 (C) |
| PARTLY | OW0363 | L0033 (C), good coil at least 2, preferably 3 |
| PARTLY | OW0347 | L0206 (C), misfire has no effect on calculated lambda |
| PARTLY | OW0356 | L0737 (untiered), MBT 31 deg BTDC at WOT 3400 rpm |
| PARTLY | OW0370 | L0936 (untiered), sea-level baro 101 kPa |
| PARTLY | OW0371 | L0943 (untiered), atmospheric = 0 on a gauge |
| OPEN Q01 | OW0332 | cam/crank offset |
| OPEN Q02 | OW0335, OW0357, OW0358 | knock retard |
| OPEN Q03 | OW0339 | lambda, EGR stuck open |
| OPEN Q04 | OW0342 | lambda during purge |
| OPEN Q05 | OW0350 | fuel trim with misfire |
| OPEN Q06 | OW0352 | curb idle rpm |
| OPEN Q07 | OW0355 | spark advance at stress idle |
| OPEN Q08 | OW0368, OW0369 | idle MAP/vacuum leak threshold |

Search budget: at most 3 regexes per fact, each run on both corpora (at most 6 `find` calls per fact). The fill ran as a
throwaway script outside the clone (`%TEMP%/t453_fill.py`, csv.DictReader/DictWriter, LF endings as `dslice.py frame`
writes). It reads each quote from its document by line number, so quotes are verbatim. A first try with a bash heredoc
failed on shell quoting before any write.

## VERIFICATION GATE
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-453 C:/4DApp/external_research/backlog_20261210/D09_wiki_only.csv; echo "exit=$?"
OK T-AUD-453: 25 facts, CONFIRMED=4 PARTLY=10 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=11, questions=8
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-451.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-453.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-454.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-451.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-453.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-451.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-453.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-455.csv
```
Success: P1 printed, exit 0; the counts equal the counts derived in readiness (c). Previous decisive failure absent:
the red run (`FAIL QUESTIONS_T-AUD-453.csv: no question rows`, `verdict ''` on every row, exit 1) no longer appears.
Step 2 lists only my three files so far (the RESULT follows) and the T-AUD-451/454/455 rows' files.

## CODE REVIEW
- No code changed. Data only: 2 CSVs (frame columns and row order unchanged; step 1 checks the frame).
- R3/R4 self-check: every CONFIRMED rests on tier C petrol (L0055, L0033); no PARTLY rests on tier X; L0128 and
  4D-rule lines are not cited; OPEN rows have empty local_id/quote/source_value/fix_value.
- Risk: OW0331 CONFIRMED depends on the inHg-to-kPa conversion (see Assumptions); a reviewer can move it to PARTLY.
- Clean: no finding open.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement (single session, plan NONE) | 2026-12-10T23:13:53Z | 2026-12-10T23:21:01Z | 7.1 | ABSENT (no context meter shown) |
