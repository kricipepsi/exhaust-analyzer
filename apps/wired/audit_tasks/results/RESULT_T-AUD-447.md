# Result

## Status
completed

## Summary
I filled `RULING_T-AUD-447.csv` for the 25 still-OPEN facts of slice D03 and searched both corpora for each fact (R2): 24 OPEN and 1 PARTLY. The PARTLY fact is NW0169, cold-temperature NO. It rests on L0649, which is untiered and says NOx rises more than threefold when the Euro 6 cycle runs at -7 °C. `QUESTIONS_T-AUD-447.csv` groups the 24 OPEN facts into 9 questions: warranty NTF/cost, LLM diagnostic accuracy, symptom spelling variants, J2012 DTC count, VIN structure, EPA archive years, EPA tampering surveys, ECU remap market and gains, and TRUE/ICCT fleet share. Step 1 prints P1.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-447.csv` (created by the First action, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-447.csv` (created by the First action, then filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-447.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-447.md`

## Commands executed
- Preconditions loop: printed `checked` with no MISSING line.
- First action: branch `audit-T-AUD-446`, porcelain showed only the T-AUD-449 files, and `dslice.py frame` printed P0.
- `dslice.py check` before the fill: exit 1 with `no question rows` and empty verdicts (the intended failure).
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/ops/corpus_grep.py [--corpus .../delta_paths_20261210.txt] find "<regex>" --max 8|10`: each regex ran in both corpora. Each row's `searches` cell lists its regexes.
- `corpus_grep.py show L0664 1562 --n 20` and `show L0649 100 --n 30`. Tier lookup: `grep -h "^L0649," source_tiers/TIERS_T-AUD-*.csv` returned no line (untiered), and `ruling.sources()['L0649']` gives tier `?`.
- The CSV fill used Python `csv` through three inline stdin scripts.
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `OK T-AUD-447: 25 facts, CONFIRMED=0 PARTLY=1 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=24, questions=9`, exit 0.
- Step 2 (`git status --porcelain`, before the commit): only the four T-AUD-447 paths, plus the RULING_/QUESTIONS_/progress-note files of T-AUD-446, 448 and 449 (parallel rows, not touched).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1 above and exited 0 |
| 2 | MET (reviewer samples) | R3/R4 rules: step 1 passes; every row's `searches` names `main:` and `delta:` regexes, at most 3 regexes per corpus per fact; the PARTLY quote is verbatim (step 1 checks it) |
| 3 | MET | step 2 output above |

## Decisions the task did not specify
- NW0169 is PARTLY rather than OPEN. L0649 speaks to cold-temperature NOx growth in spark-ignition cars: same direction, other condition (Euro 6 lab cycle at -7 °C, not remote sensing near 30 °F), and an untiered document. R3 lists both of these as PARTLY. fix_value is `NOx > 3x at -7 °C (19 °F) ambient, Euro 6 cycle`.
- A theme regex shared by several facts (for example the remap regex for NW0085-NW0090) appears in the `searches` cell of each of those facts. It was run once.
- Q01-Q09 group by topic, as the slice gives it (DNALab research index). Not all of these are petrol-engine facts (warranty, VIN, market), so I wrote the claims in the R6 style but adapted the "petrol engine, condition" opening to the topic.
- `impl_guard` refused a helper script file outside the write scope, so the CSV edits ran as inline `csv`-module scripts.

## Pre-existing changes preserved
The untracked RULING_/QUESTIONS_/progress-note files of T-AUD-446, 448 and 449 were not opened, staged or edited.

## Rollback
`git -C C:/4DApp/repo revert <this task's commits>` on `audit-T-AUD-446`, or before Cowork applies the files, delete the four files of this task.

## Remaining risks or uncertainties
- NW0169 PARTLY rests on one secondary sentence in L0649 (it cites ref [30]). If the reviewer judges "NOx multiplier at -7 °C" to be another quantity than "NO doubling near 30 °F", flip it to OPEN under a new or existing question.
- Several facts are LEGAL_LIMIT (NW0077, NW0079, NW0183, NW0184). They need a tier A source (SAE J2012, 49 CFR 565, ISO 3779), and none is in the local corpora.

## Branch and log
See the lines appended below after the commit.

```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 240d8595..HEAD
40df4c0e audit(T-AUD-447): local ruling of D03 slice, 24 OPEN 1 PARTLY, 9 questions
```
A second commit (this appendix) follows the one above on the same branch.
