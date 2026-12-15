# Result

## Status
completed

## Summary
Slice D26 (25 still-OPEN wiki-only facts) is ruled from the two local-literature corpora:
CONFIRMED=0, PARTLY=10, CONTRADICTED=0, DESIGN_PARAMETER=6, OPEN=9. The 9 OPEN facts are grouped into 5 research
questions (Q01 lambda heavily-lean edge, Q02 CO+CO2+O2 sum bands, Q03 worn-ring HC at 2500 rpm, Q04 cam-timing HC
floors, Q05 idle NOx in three fault states). The 10 PARTLY rows rest on the Crypton fault chart L0124 (tier C, petrol).
It gives qualitative Low/High per gas and no numbers. The 6 DESIGN_PARAMETER rows are the `high_idle_*` example values
of the GasLabPayload jsonc block (GAS_VOCABULARY.md:523-528).

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-470.csv` (created by the frame, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-470.csv` (created by the frame, then filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-470.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-470.md` (this file)

## Commands executed
- Preconditions loop: `checked`, no MISSING.
- First action: branch `audit-T-AUD-446`; status showed only the T-AUD-467..469 files; frame printed P0.
- About 25 `corpus_grep.py find` calls over the main and delta corpora (each row's regexes are in `searches`; at most 6
  per fact), and `show` on L0921:1530, L0124:1, L0929:20, L0130:20, L0157:185.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- Fill: Python `csv` module through stdin heredocs (no script file).
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-470 C:/4DApp/external_research/backlog_20261210/D26_wiki_only.csv
OK T-AUD-470: 25 facts, CONFIRMED=0 PARTLY=10 CONTRADICTED=0 DESIGN_PARAMETER=6 OPEN=9, questions=5
exit 0
```
Before the fill the same command printed `FAIL QUESTIONS_T-AUD-470.csv: no question rows` and `FAIL W1243: verdict ''`
(exit 1); that failure is gone. Step 2 (`git status --porcelain` before commit): only my four files and the
T-AUD-469/471 files of the parallel rows (full listing in the note's VERIFICATION GATE).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 `OK T-AUD-470: 25 facts, ... questions=5`, exit 0 |
| 2 | MET (reviewer to sample) | each verdict follows R3/R4, and each non-DESIGN_PARAMETER `searches` cell holds `main: ...; delta: ...` regexes. The reviewer re-runs a sample of searches and re-reads the quotes (L0124 lines 14, 17, 18). |
| 3 | MET | step 2 lists only the four Files-to-touch paths plus the T-AUD-469/471 parallel-row files |

## Decisions the task did not specify
- W1365-W1370 (`high_idle_*` jsonc payload fields): DESIGN_PARAMETER as wiki examples, `searches` = `not searched: DESIGN_PARAMETER (R2 exempts it)`.
- Qualitative Low/High rows of L0124 count as "same direction" for PARTLY; `fix_value` gives the qualitative value with "(no ppm/% value stated)".
- W1544 (timing over-advanced CO2 13.0-16.0 %): L0124 says Low CO2, the opposite direction. There is no number and no
  stated engine state, so R3 does not make it CONTRADICTED. I ruled it PARTLY, and its note flags the disagreement for
  review.
- W1518-W1520 (HIGH_COMBUSTION_TEMP) use L0124's "hot running engine" (thermostat/ECT) row. The condition difference is in each note.
- The idle-NOx rows stay OPEN (Q05). The tier C near-misses point to higher NOx and give no number.

## Pre-existing changes preserved
The untracked files of T-AUD-467..469 and T-AUD-471 were not touched or staged. T-AUD-467/468 committed their files
on the shared branch during this session.

## Rollback
`git -C C:/4DApp/repo revert <my commit(s)>` on `audit-T-AUD-446`, or delete the four files before Cowork applies them.

## Remaining risks or uncertainties
- PARTLY verdicts rest on one qualitative chart. A reviewer may prefer OPEN for some of them.
- W1544 may deserve CONTRADICTED or OPEN after review.
- The Bash heredoc tooling failed on one long script. I split the edit; the content is unchanged and step 1 verifies it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 34b9086f..HEAD   # base = HEAD when I staged; shared branch
4dff8287 audit(T-AUD-470): rule D26 slice (10 PARTLY, 6 DESIGN_PARAMETER, 9 OPEN, 5 questions)
fa8bd243 ledger(T-AUD-468): accept; answer row T-AUD-500
43f07728 audit(T-AUD-468): apply D24 ruling to RULINGS.csv; FACTS rebuilt
```
My commit is 4dff8287 plus the follow-up commit that adds this section. fa8bd243 and 43f07728 are Cowork's T-AUD-468
commits on the same shared branch. HEAD at First action was 65d2d2a.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line | 2026-12-10T23:57:54Z | 2026-12-11T00:06:23Z | 8.5 (509 s, computed with `date -d`) | ABSENT |
