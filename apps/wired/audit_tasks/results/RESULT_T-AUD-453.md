# Result

## Status
completed

## Summary
Slice D09 (25 still-OPEN wiki facts, OBDLab wiki lines 1067-1218: valve timing, EGR, EVAP, misfire, spark timing, spark
burn line, coil oscillations, idle MAP/vacuum) ruled from the two local corpora. Step 1 prints
`OK T-AUD-453: 25 facts, CONFIRMED=4 PARTLY=10 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=11, questions=8`, exit 0.

- CONFIRMED (tier C): OW0331 idle MAP 27-40 kPa (L0055, 18-22 inHg converted); OW0360/OW0361 burn line < 0.75 ms /
  > 2 ms and OW0362 < 2 coil oscillations (L0033, AutoTap).
- PARTLY: OW0337, OW0338, OW0364, OW0366, OW0367 (L0055); OW0363 (L0033: good coil at least 2, preferably 3);
  OW0347 (L0206 Crypton: misfire has no effect on calculated lambda); OW0356 (L0737 untiered: MBT 31 deg BTDC at WOT
  3400 rpm); OW0370 (L0936 untiered: 101 kPa baro); OW0371 (L0943 untiered: atmospheric = 0 on a gauge).
- OPEN, 8 questions: Q01 cam/crank offset; Q02 knock retard (3 facts); Q03 lambda with EGR stuck open; Q04 lambda during
  purge; Q05 fuel trim with misfire; Q06 curb idle rpm; Q07 spark advance at stress idle; Q08 idle MAP/vacuum leak
  threshold (2 facts).
- Notable for review: OW0364 pairs 25-35 kPa with 18-22 inHg in the wiki, but 18-22 inHg is about 27-40 kPa (the band
  of OW0331). The fix_value of OW0364/OW0338 records this.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement (single session, plan NONE) | 2026-12-10T23:13:53Z | 2026-12-10T23:21:01Z | 7.1 | ABSENT (no context meter shown) |

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-453.csv` (created by First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-453.csv` (created by First action, 8 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-453.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-453.md` (this file)

## Commands executed
- Preconditions loop: `checked`, no MISSING.
- First action: branch `audit-T-AUD-446`; porcelain listed only T-AUD-450..452 row files; `wrote RULING_T-AUD-453.csv (25 facts) and QUESTIONS_T-AUD-453.csv (header only)` (P0).
- Red check before fill: `dslice.py check T-AUD-453 ...` exit 1 (`FAIL QUESTIONS_T-AUD-453.csv: no question rows`, `verdict ''` for every row).
- Searches: `$PY -I $CG find "<regex>" --max N` and `$PY -I $CG --corpus $DELTA find ...` (regexes per fact in the `searches` column, at most 3 regexes × 2 corpora per fact); reads with `$PY -I $CG show L#### <line> --n 30`; tiers with `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- Fill: `C:/4DApp/.venv/Scripts/python.exe -I %TEMP%/t453_fill.py` (csv module; quotes read from the documents by line number).
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-453 C:/4DApp/external_research/backlog_20261210/D09_wiki_only.csv; echo "exit=$?"
OK T-AUD-453: 25 facts, CONFIRMED=4 PARTLY=10 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=11, questions=8
exit=0
```
(re-run after the commit: same output, exit 0). Expected success: P1 with exit 0; the counts equal the counts derived in
readiness (c) before the fill. Previous decisive failure (exit 1, `no question rows`, empty verdicts) is absent.

Step 2 (`git status --porcelain`) before the commit listed my three files plus only the RULING_/QUESTIONS_/note files of
T-AUD-451, 454 and 455; after the commit of this RESULT, only those parallel rows' files remain.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline a6c64de..HEAD   (T-AUD-453 commits; the shared branch also holds other rows' commits)
8efa1918 data(T-AUD-453): local ruling of D09 slice (4 CONFIRMED, 10 PARTLY, 11 OPEN, 8 questions)
```
This RESULT is committed next as `docs(T-AUD-453): RESULT` on the same branch.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 and exit 0 (above) |
| 2 | MET (pending reviewer sample) | each verdict follows R3/R4 (CONFIRMED only on tier C petrol L0055/L0033; no PARTLY on tier X; OPEN rows have empty evidence columns); every `searches` cell is `main: ...; delta: ...` with the regexes run; quotes copied by line number from the documents |
| 3 | MET | step 2 lists only this task's files and the parallel rows' (T-AUD-451/454/455) files |

## Decisions the task did not specify
- Unit conversion inHg vacuum ↔ kPa MAP (sea-level baro 101 kPa = 29.9 inHg, from L0936) to compare L0055's 18-22 inHg with kPa facts. It decides OW0331 CONFIRMED; without it OW0331 would be PARTLY.
- Facts that L0055 supports only in direction (low vacuum with retarded timing/cam or stuck-open EGR, no number) are PARTLY with fix_value "no value stated"; leak/restriction thresholds with no directional support for the number stay OPEN.
- Quote for a long one-line paragraph (L0936, L0737, L0943) is an exact sentence substring of the cited line.
- OW0363: "at least two and preferably three or more" read as a minimum of 2, so PARTLY, not CONFIRMED.
- OW0371 rests on a gauge-pressure statement (boost gauge reads 0 at atmospheric) as the closest quantity to "0 inHg vacuum engine off".
- The fill script lives outside the clone (`%TEMP%/t453_fill.py`) because a bash heredoc failed on quoting.

## Pre-existing changes preserved
The untracked files of rows T-AUD-450..455 were not touched or staged. Commits by explicit path only.

## Rollback
`git -C repo revert 8efa1918` and the RESULT commit on `audit-T-AUD-446` (or `git rm` the four files on that branch).

## Remaining risks or uncertainties
- OW0331 CONFIRMED rests on the unit conversion; OW0364's wiki inHg/kPa pairing is inconsistent with that conversion.
- L0737, L0936, L0943 are untiered; their PARTLY rulings could change if Cowork tiers them.
- L0878 (tier B) Fig. 5 holds spark advance at 4000 rpm, but its values are not in the text extract (Q07).
