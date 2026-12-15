# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of slice D19 (timing, O2-sensor bias and Si poisoning, worn engine, air-leak triangle,
flat cam, GDI valve carbon, FPR rupture). I searched both local corpora for each fact. Result: PARTLY=6,
CONTRADICTED=2, OPEN=17, CONFIRMED=0, DESIGN_PARAMETER=0. The 17 OPEN facts are grouped into 7 questions (Q01-Q07).
The two CONTRADICTED rows rest on L0133 (Crypton, tier C), line 46. That line says a silicon glaze raises the
sensor's minimum voltage, so the fuel system runs lean. This is the opposite of the wiki's stuck-low sensor at
0.10-0.15 V and λ 0.86 rich (W0476, W0479).

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-463.csv` (created by the First action, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-463.csv` (created by the First action, then 7 rows added)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-463.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-463.md` (this file)

## Commands executed
- Preconditions loop: printed `checked` and no `MISSING` line.
- First action: branch `audit-T-AUD-446`. Porcelain showed only the T-AUD-460..462 parallel files. `dslice.py frame` printed P0.
- About 40 `corpus_grep.py find` calls (main and `--corpus $DELTA`) and `show` reads of L0010, L0012, L0122, L0133,
  L0157, L0158, L0526 and L0714. No fact used more than 6 `find` calls. Each fact's regexes are in its `searches` cell.
- Tier lookups: `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- The fill used Python `csv` in three chunks plus one chunk for the questions. Only the 8 fill columns changed.
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-463 C:/4DApp/external_research/backlog_20261210/D19_wiki_only.csv
OK T-AUD-463: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=2 DESIGN_PARAMETER=0 OPEN=17, questions=7
exit=0
```
I ran it again after the commit and got the same line with exit 0. The earlier decisive failure is gone. Before the
fill, the check printed `FAIL QUESTIONS_T-AUD-463.csv: no question rows` and 25 `verdict ''` lines.

Before the commit, `git status --porcelain` listed only my three files plus the T-AUD-466..468 parallel rows'
progress notes, RULING_ files and QUESTIONS_ files.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed P1 (`OK T-AUD-463: 25 facts, ... questions=7`), exit 0 |
| 2 | MET (pending reviewer sample) | Each verdict cites one document. No tier X document and no L0128 is used. CONTRADICTED rests on tier C L0133. Each `searches` cell names `main:` and `delta:` regexes. Every quote was asserted as a substring of its source line before the write. |
| 3 | MET | Step 2 lists only my files and the parallel rows' files (T-AUD-466..468) |

## Decisions the task did not specify
- W0476 and W0479 are CONTRADICTED although the source gives no number. The source states the opposite direction for
  the same quantity under the same condition, and I read that as "a different value" (R3). If the reviewer wants a
  number, both rows can move to OPEN in Q03 without loss.
- W0482 (`e.g. λ_gas 0.86 vs λ_OBD 1.07`) is OPEN, not DESIGN_PARAMETER. It is worded as an example, but it states a
  fault signature.
- W0544 is OPEN, not PARTLY. L0526 bounds CO + CO2, which is a different quantity from CO + CO2 + O2.
- W0567: the quote is line 157 of L0012 ("Running too rich – High negative fuel trim corrections..."). Line 158, which
  names the FPR diaphragm, is cited in `source_value`.
- Quotes are exact substrings of one line, not whole long lines. The sibling rows do the same.

## Pre-existing changes preserved
I did not touch, stage or commit the parallel rows' untracked files (T-AUD-460..462 at the start, T-AUD-466..468 at
the finish).

## Rollback
`git -C C:/4DApp/repo revert 6ab465b9` (and the RESULT commit). These are new files only, so nothing else is affected.

## Remaining risks or uncertainties
- The two CONTRADICTED rows rest on one trade line (L0133, line 46) with no numeric value.
- L0714 (W0561) is untiered. It covers PFI intake valve deposits, not GDI.
- Tier X hits were not used as evidence: L0010 (FPR STFT -12 %/-11 %) and L0152 (FPR CO > 6 %).
- `## Time` in the note: 9.8 min (23:44:09Z-23:53:56Z, 587 s from `date -d` arithmetic). Context use is ABSENT
  (not measurable here).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 9c7efc1c..HEAD
6ab465b9 audit(T-AUD-463): rule D19 slice (25 facts: 6 PARTLY, 2 CONTRADICTED, 17 OPEN, 7 questions)
```
Base `9c7efc1c` was the branch HEAD just before my commit. The parallel rows committed between my First action
(HEAD `4da6b485`) and that point. This RESULT is committed after it as `docs(T-AUD-463): RESULT`.
