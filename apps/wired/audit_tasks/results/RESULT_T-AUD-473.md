# Result

## Status
completed

## Summary
All 11 still-OPEN facts of slice D29 now have a verdict: PARTLY=5, CONTRADICTED=1, OPEN=5. No fact is CONFIRMED or
DESIGN_PARAMETER. The OPEN facts go into 2 research questions: Q01 is the lambda of an EGR-dilution misfire, and Q02 is
the gas signature of an internal coolant leak. The decisive finding is W1671. L0157 (tier C, Toyota training text) gives
"High HC, low CO, and high O2" for a misfire from a lean or EGR-diluted mixture. The wiki gives CO 1.5-15 % vol for that
fault. For the two UK idle-CO facts (W1694, W1695), the only local evidence is the Swedish 0.5 % vol idle limit
(L0526, tier B). That is a different jurisdiction, so both facts are PARTLY.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-473.csv` (created by First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-473.csv` (created by First action, 2 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-473.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-473.md`

## Commands executed
- Preconditions loop: `checked`, no `MISSING`.
- First action: branch `audit-T-AUD-446`, porcelain = T-AUD-471/472 files only, then P0.
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/ops/corpus_grep.py [--corpus $DELTA] find "<regex>" --max N`: 13
  regexes, each run in both corpora (the regexes are in each row's `searches`). At most 6 find calls per fact.
- `corpus_grep.py show` on L0526, L0715, L0158, L0122, L0134, L0157, L0145, L0148, L0720, L0557.
- `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv` for every cited document.
- The CSV fill used a throwaway script outside the repo (`%TEMP%/t473/fill.py`, `csv.DictReader`/`DictWriter`, LF).
  The quotes were copied by line number from the source files.
- Verification steps 1 and 2.

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-473 C:/4DApp/external_research/backlog_20261210/D29_wiki_only.csv
OK T-AUD-473: 11 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=1 DESIGN_PARAMETER=0 OPEN=5, questions=2
exit 0
```
Before the fill, the same command failed with `FAIL QUESTIONS_T-AUD-473.csv: no question rows` and empty-verdict
FAILs (exit 1). Those failures are now absent. Step 2 (`git status --porcelain`) listed only this row's files and the
files of parallel row T-AUD-472.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 `OK T-AUD-473: 11 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=1 DESIGN_PARAMETER=0 OPEN=5, questions=2`, exit 0 |
| 2 | MET (subject to reviewer sample) | every `searches` cell names its main and delta regexes; the verdicts rest on tier B-D documents (no X, no L0128); CONTRADICTED rests on tier C petrol L0157; the quotes were checked verbatim by step 1 |
| 3 | MET | step 2 output in the progress note: only `### Files to touch ###` paths and the T-AUD-472 files |

## Decisions the task did not specify
- W1671 is CONTRADICTED on a direction ("low CO"), not a number. The source states no rpm, and I read its general
  analyser rule as covering idle. If the reviewer reads the missing rpm as a different condition, the row becomes PARTLY
  with the same evidence.
- W1694 (LEGAL_LIMIT) is PARTLY on tier B L0526. `dslice.py check` requires tier A only for CONFIRMED and CONTRADICTED.
  The Swedish jurisdiction is the condition difference.
- W1669 rests on L0158 (tier D). It says directly that a saturated canister causes a rich mixture. L0122 (tier C) only
  lists the canister as a cause of high CO, so I named it in the note and did not use it as the source.
- The coolant-leak facts (4) are grouped into one question by fault family. The EGR lambda fact has its own question.
- The L0157 quotes keep the U+2022 bullet that stands in the source line.

## Pre-existing changes preserved
The untracked files of T-AUD-471 (committed by that row during this session as `3708e3bf`) and T-AUD-472 were not
touched or staged.

## Rollback
`git -C C:/4DApp/repo revert <this commit>` on `audit-T-AUD-446`, or before the commit, delete the four untracked files.

## Remaining risks or uncertainties
- W1671 CONTRADICTED gives no numeric fix value. A fix row needs a numeric source, and Q01's research may supply one.
- W1694 and W1695 still need a tier A UK source for the 1995-08-01 to 2002-08-31 date range. Local literature has none.
- Time was read from `date -u`: 5.5 minutes in total. The context use was not measured (ABSENT).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 3708e3bf..HEAD
5ef703b1 ledger(T-AUD-471): accept; answer row T-AUD-504
5d570ec7 audit(T-AUD-471): apply D27 ruling to RULINGS.csv; FACTS rebuilt
339eece5 audit(T-AUD-473): rule D29 slice (11 facts: PARTLY=5 CONTRADICTED=1 OPEN=5, 2 questions)
547d0a1c audit(T-AUD-471): RESULT
```
Base `3708e3bf` is the branch HEAD before this row committed (T-AUD-471). This RESULT update is a second commit on the same branch. The branch is shared by the batch: 339eece5 is this row's commit, and 547d0a1c, 5d570ec7 and 5ef703b1 belong to T-AUD-471 and Cowork.

Final state at the finish line (`git -C repo log --oneline 3708e3bf..HEAD`, this row's commits only): `339eece5` (the
four files) and `23c2687b` plus this note commit (the RESULT). **Commit attribution defect:** the branch-and-log update
of this RESULT (11 lines) was staged when the T-AUD-472 implementer committed, and it landed in their commit `f2da37a9`
(`git show --stat f2da37a9` lists `RESULT_T-AUD-473.md | 11`). The content is correct and on the branch. I did not rewrite
another row's commit on the shared branch. Cowork may want to note that T-AUD-472's commit holds one of this row's files.
