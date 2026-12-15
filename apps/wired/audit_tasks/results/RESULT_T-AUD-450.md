# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of D06 slice T-AUD-450 from the two local-literature corpora. Verdicts: 1 CONFIRMED (OW0228, L0053 tier C), 6 PARTLY (OW0181 L0705 untiered; OW0229/OW0236/OW0240 L0053 tier C; OW0231 L0936 untiered; OW0234 L0951 tier C) and 18 OPEN. The OPEN facts are grouped into 8 standalone research questions: Q01 rear/front switch ratio, Q02 catalyst-monitor rpm band, Q03 misfire % for catalyst damage, Q04 backpressure, Q05 IR outlet-inlet delta, Q06 downstream O2 voltages, Q07 MAP at StI, Q08 O2 voltage during misfire. Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-450.csv` (created by the First action, FILL columns filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-450.csv` (created by the First action, 8 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-450.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-450.md`

## Commands executed
- Preconditions loop → `checked`, no MISSING.
- First action → branch `audit-T-AUD-446`, P0 `wrote RULING_T-AUD-450.csv (25 facts) and QUESTIONS_T-AUD-450.csv (header only)`.
- Red check before the fill: `dslice.py check T-AUD-450 ...` → `FAIL ...: verdict '' not one of [...]` for every row.
- `corpus_grep.py find` on main and `--corpus $DELTA`, with at most 3 regexes per fact (≤ 6 `find` calls). The regexes are in each row's `searches` cell. Hits were read with `corpus_grep.py show L#### <line> --n ...`. Tiers came from `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- Fill: Python on stdin with the `csv` module (5 row chunks and 1 questions chunk). Each quote was read programmatically from its source line.
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-450 C:/4DApp/external_research/backlog_20261210/D06_wiki_only.csv; echo "exit=$?"
OK T-AUD-450: 25 facts, CONFIRMED=1 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=18, questions=8
exit=0
```
The earlier decisive failure (`verdict ''` on all 25 rows) is gone. Step 2 (`git status --porcelain`, before the commit) listed only this row's four kinds of file and the files of parallel rows T-AUD-451..453. I also compared the file with the frame in memory (`dslice.frame()`, non-FILL columns and row order): 25/25 rows, 0 differences.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 output above: P1, exit 0 |
| 2 | MET (reviewer sample pending) | Verdicts follow R3/R4: CONFIRMED rests only on tier C (L0053); PARTLY rests on tier C or untiered sources, never tier X; OPEN rows leave the evidence columns empty. Each `searches` cell lists its regexes as `main: ...; delta: same ...`. The reviewer re-runs a sample. |
| 3 | MET | step 2 lists only the `### Files to touch ###` paths and parallel rows' files (451-453 notes, RULING_/QUESTIONS_) |

## Decisions the task did not specify
- In `searches` I wrote `delta: same three` (or `same two`) instead of repeating each regex. The delta search used exactly the main regexes.
- OW0228 is CONFIRMED: L0053 states the 0.1-0.9 V swing for closed-loop running with no rpm, and I read warm idle as inside that condition.
- PARTLY rows that rest on an untiered source with the same value carry that value as `fix_value`, because `check` requires a `fix_value`.
- OW0231: the quote is one full sentence taken from a long single-line paragraph (L0936 line 27), not the whole line.
- Facts with only tier X numeric evidence, or evidence for a different quantity (an L0522 converter maximum, an L0653 switch point), are OPEN rather than PARTLY. The near-misses are in `why_suspect`.
- OW0229: the frame says SI, but the wiki line places 2-5 Hz in the StI column. I recorded this in `note` and left the frame unchanged.

## Pre-existing changes preserved
- At the start, `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` was modified. It was Cowork's T-AUD-447 apply, later committed as `1ed5e5d2`. I did not touch it.
- The parallel rows' untracked files (T-AUD-446/448/449/451-453) were not touched or staged.

## Rollback
`git -C C:/4DApp/repo revert <commits below>` on `audit-T-AUD-446`, or `git restore`/`rm` of the four paths before Cowork applies them.

## Remaining risks or uncertainties
- OW0228 CONFIRMED depends on reading "no rpm stated" as covering idle. If the reviewer reads the condition strictly, it becomes PARTLY.
- Backpressure (Q04) and IR delta (Q05) have trade-textbook numbers only in a tier X compiled excerpt (L0913, Goodheart-Willcox). An original tiered copy of that textbook would settle them locally.
- `## Time` context percentage is ABSENT (not visible to the session).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 6a09d03e..HEAD
a6c64de5 audit(T-AUD-450): rule D06 slice locally (1 CONFIRMED, 6 PARTLY, 18 OPEN, 8 questions)
```
Base `6a09d03e` is the shared-branch HEAD just before my first commit. Cowork committed to the shared branch while this row ran (HEAD was f4a1cf8f at the First action). This RESULT is committed in a second commit on the same branch.
