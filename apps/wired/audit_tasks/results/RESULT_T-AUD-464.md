# Result

## Status
completed

## Summary
Searched both local corpora (main and the PDF-extract delta) for the 25 still-OPEN facts of slice D20. These are oil and mechanical fault signatures in `labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:50-106`: FPR diaphragm LTFT, GDI HPFP seal leak, worn valve seals, worn piston rings, catastrophic oil burning, and the q4 field cases for rings, valve seals and stuck-open PCV. No tier A-D document gives these values under these conditions. Every numeric hit fits one of three cases:
- It is in a tier-X file: L0010, L0150, L0152, L0156 or L0921.
- It is for another quantity or condition: L0154 (tier D), 2000 ppm HC for a fouled-plug misfire; L0910 (tier B), 3.0 % CO as an analyser tolerance step; L0595/L0735, lambda 0.988 in catalyst bench tests.
- It has no number: L0158 (tier D), a plugged PCV gives elevated CO.

So all 25 facts are OPEN, grouped into 7 research questions (Q01-Q07). Near-miss evidence is in `why_suspect`.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-464.csv` (created by First action; filled `verdict`, `question`, `searches`, `note`)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-464.csv` (created by First action; 7 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-464.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-464.md` (this file)

## Commands executed
- First action (printed `audit-T-AUD-446`, parallel-row files only, then P0 `wrote RULING_T-AUD-464.csv (25 facts) and QUESTIONS_T-AUD-464.csv (header only)`); Preconditions (`checked`, no `MISSING`).
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/ops/corpus_grep.py [--corpus $DELTA] find "<regex>" --max N`: 19 regexes, each listed in the row's `searches`, with at most 6 `find` calls per fact.
- `corpus_grep.py show` on L0010:120, L0150:76, L0152:1, L0154:118, L0158:90, L0910:236, L0921:1512.
- `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv` for L0010, L0012, L0150, L0152, L0156, L0158, L0910, L0921 (L0667, L0701 in none: untiered).
- Fill: `C:/4DApp/.venv/Scripts/python.exe -I -` with `csv.DictReader`/`DictWriter` and `csv.writer` (stdin, see Decisions).
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-464 C:/4DApp/external_research/backlog_20261210/D20_wiki_only.csv`
  -> `OK T-AUD-464: 25 facts, CONFIRMED=0 PARTLY=0 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=25, questions=7`, exit 0. No fail line.
- Step 2: `git status --porcelain` after the commit: only parallel-row files (T-AUD-463/466 RULING_/QUESTIONS_/notes untracked; RESULT_T-AUD-465.md staged by its row). Before my commit, my three files also showed as `??`. This RESULT shows as `??` until its commit.

Branch and log (base = HEAD before my first commit, `f2ddf0fa`):
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline f2ddf0fa..HEAD
6b267f07 audit(T-AUD-464): rule D20 slice (25 facts OPEN, 7 questions)
```
This RESULT is committed in a second commit on the same branch, `docs(T-AUD-464): result`, right after this file is written.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed P1 `OK T-AUD-464: 25 facts, CONFIRMED=0 PARTLY=0 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=25, questions=7`, exit 0 |
| 2 | MET (pending reviewer sample) | Every row is OPEN with `local_id`/`quote`/`source_value`/`fix_value` empty (R4). Each `searches` cell names main and delta regexes (R2). No tier A-C hit speaks to the quantity under the condition (R3). The reviewer can re-run any regex from the `searches` cells. |
| 3 | MET | Step 2 lists only my four paths and the parallel rows' files |

## Decisions the task did not specify
- impl_guard refused a throwaway fill script at `C:/4DApp/recheck/t464_fill.py` (not in Files to touch). I ran the same `csv`-module code from stdin, so no file outside scope was written.
- A regex run once in a corpus counts against every fact it serves. No fact lists more than 6 `find` calls.
- Rows W0607-W0619 (q4 "field case" values) are OPEN, not DESIGN_PARAMETER. The wiki presents them as field-documented engine readings, not tool choices.
- W0601 (HC > 2000 ppm, catastrophic oil burning) is OPEN, not PARTLY. The 2000 ppm hits are for misfire, a different fault (R3: a hit that matched the number but not the condition).
- Base for the log is `f2ddf0fa`, the shared branch HEAD before my commit. The task names no base, and other rows commit to the same branch.
- Grouped into 7 questions by fault family. Q06 combines the ring and valve-seal field cases because a single field-data source would answer both.

## Pre-existing changes preserved
Parallel rows' files (T-AUD-462/463/465/466 RULING_/QUESTIONS_/notes, staged RESULT_T-AUD-465.md) were not edited, staged or committed by me. Commits used explicit paths.

## Rollback
`git -C C:/4DApp/repo revert <sha>` for 6b267f07 and the RESULT commit on `audit-T-AUD-446`. No other state changed.

## Remaining risks or uncertainties
- The searches cover only the 19 regexes listed. A document that states the values in other words (for example a table without the fault name on the same line) could have been missed.
- Context use is ABSENT (no meter in the session). Wall-clock was 5 min from First action to verification.
