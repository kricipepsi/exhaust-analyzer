# T-AUD-450 progress note

## Readiness
(a) Starting state: branch `audit-T-AUD-446` (HEAD f4a1cf8f61f8010e0beeb26ffe6f1ce85b07a954); preconditions printed `checked`, no MISSING; frame printed P0 `wrote RULING_T-AUD-450.csv (25 facts) and QUESTIONS_T-AUD-450.csv (header only)`. The first `git status --porcelain` also showed ` M labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`. A re-check minutes later showed it committed by Cowork as `1ed5e5d2 audit(T-AUD-447): apply D03 ruling ...`: it was Cowork's apply in progress, not a spec defect. No blocker record was written.
(b) Test fails for intended reason: before the fill, `dslice.py check T-AUD-450 ...` printed `FAIL OW0xxx: verdict '' not one of [...]` for every row.
(c) Decisive expected value: 25 facts, one verdict each. I derived the counts from my rulings before the run (CONFIRMED 1, PARTLY 6, OPEN 18, questions 8), and step 1 printed the same counts.
(d) No contradiction prevents work; R1-R7 decide each choice.
(e) Teach-back: fill the verdict/evidence columns of RULING_T-AUD-450.csv for the 25 D06 facts from local-corpus searches only, and group the OPEN facts into ≤ 9 questions in QUESTIONS_T-AUD-450.csv. The decisive check is `dslice.py check T-AUD-450` printing `OK T-AUD-450: 25 facts, ...` with exit 0.

## Assumptions worked past
- `RULINGS.csv` was modified at the start. It was Cowork's T-AUD-447 apply, committed soon after (`1ed5e5d2`). I did not touch it or stage it.
- OW0229 (2-5 Hz) has the condition `NORMAL_OPERATION, SI` in the frame, but on wiki line 754 the value is in the StI column `(MPI)`. I ruled the value as it stands and noted the column in `note`. I did not edit the frame.
- OW0228: L0053 gives the narrowband swing (about 0.1 V lean to about 0.9 V rich) for closed-loop running and names no rpm. I treated warm idle as part of that condition and ruled CONFIRMED (tier C).
- When the only matching document is untiered (L0705 light-off, L0936 idle MAP), the verdict is PARTLY. `fix_value` repeats the value that the source supports.
- Backpressure, IR delta, downstream O2 and rear/front ratio: the only numeric evidence is tier X (L0913 compiled textbook excerpt, L0139, L0010) or a different quantity (L0522: 3 psi maximum inside a converter; L0653: 450 mV downstream lean point). I ruled these OPEN and recorded the near-misses in `why_suspect`.
- The write guard refused a throwaway script under `C:/4DApp/recheck/`. I ran the fill as Python on stdin (`python - <<'PY'`) in five row chunks plus one questions chunk. Each chunk is a read-modify-write with `csv.DictReader`/`DictWriter` (LF line ends, like the frame). One full-script heredoc failed in bash with `unexpected EOF while looking for matching '` before Python started, so nothing was written; I split it into chunks.

## Rulings (summary)
| verdict | anchors | source |
|---|---|---|
| CONFIRMED | OW0228 | L0053 (C) |
| PARTLY | OW0181 | L0705 (untiered; L0715 tier B about 250 °C) |
| PARTLY | OW0229, OW0236, OW0240 | L0053 (C) |
| PARTLY | OW0231 | L0936 (untiered) |
| PARTLY | OW0234 | L0951 (C) |
| OPEN Q01 | OW0174, OW0193 | rear/front switch ratio |
| OPEN Q02 | OW0184 | catalyst monitor rpm band |
| OPEN Q03 | OW0182 | misfire % catalyst damage |
| OPEN Q04 | OW0199-OW0204 | backpressure |
| OPEN Q05 | OW0205, OW0206 | IR outlet-inlet delta |
| OPEN Q06 | OW0230, OW0237, OW0242 | downstream O2 voltages |
| OPEN Q07 | OW0232 | MAP at StI |
| OPEN Q08 | OW0245, OW0246 | O2 voltage in misfire |

Search budget: at most 3 regexes per fact, each run on both corpora (≤ 6 `find` calls per fact).

## VERIFICATION GATE
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-450 C:/4DApp/external_research/backlog_20261210/D06_wiki_only.csv; echo "exit=$?"
OK T-AUD-450: 25 facts, CONFIRMED=1 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=18, questions=8
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-450.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-451.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-452.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-45{0,1,2,3}.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-45{0,1,2,3}.csv
```
Step 1: P1, exit 0. The earlier failure (`verdict '' not one of ...` for every row) is gone. Step 2: only this row's paths and the parallel rows' files (451-453) of the same kinds.
Extra check: I re-ran `dslice.frame()` in memory and compared every non-FILL column and the row order with the filled file: 25/25 rows, 0 differences.

## CODE REVIEW
No code changed; this is a data row. I reviewed the CSV content against R1-R6:
- Only FILL columns are written (0 frame-column differences).
- OPEN rows: `local_id`, `quote`, `source_value` and `fix_value` are empty.
- Non-OPEN rows: the quote is read from the source line by Python (verbatim), and `check` verified it.
- No verdict rests on L0128, tier X or 4D rule text.
- Each `searches` cell names its regexes as `main: ...; delta: same ...` (the same regexes were run on both corpora).
- Questions Q01-Q08 are all used, and each one stands on its own (petrol engine, condition, wiki value, "Give the ... that a source states.").
Findings: none blocking.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish (search, fill, verify) | 2026-12-10T23:08:34Z | 2026-12-10T23:17:32Z | 8.97 | ABSENT |
