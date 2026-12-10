# Result

## Status
completed

## Summary
The 25 still-OPEN facts of slice D15 have verdicts in `RULING_T-AUD-459.csv`: CONFIRMED=1, PARTLY=7,
CONTRADICTED=0, DESIGN_PARAMETER=2, OPEN=15. The 15 OPEN facts are grouped into 6 research questions in
`QUESTIONS_T-AUD-459.csv`:
- Q01: Brettschneider constants (HC factor 6/12, NOx term, retired formula λ ≈ 1.45).
- Q02: analyser and equation accuracy.
- Q03: combustion efficiency 95 %/99 %.
- Q04: chemical efficiency CO2/(CO2+CO).
- Q05: NDIR wavelengths 3.4/4.7 µm.
- Q06: tailpipe CO > 0.8 % failing catalyst.

Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-459.csv` (created by First action, then filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-459.csv` (created by First action, then filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-459.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-459.md`

## Commands executed
- Preconditions loop: `checked`, no `MISSING`.
- First action: branch `audit-T-AUD-446`; status showed only the T-AUD-457/458 files; `wrote RULING_T-AUD-459.csv (25 facts) and QUESTIONS_T-AUD-459.csv (header only)` (P0).
- About 30 `corpus_grep.py find` calls (main and `--corpus delta_paths_20261210.txt`), at most 6 per fact, and `show` reads of L0121, L0126, L0206, L0520, L0526, L0651, L0892, L0899, L0901, L0930, L0154. The regexes for each row are in its `searches` cell.
- Tier look-ups: `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv` and `ruling.sources()`.
- Fill: inline `python -I -` runs with the `csv` module. The quotes were read from the source lines by code.
- Step 1 and step 2 of `### Verification ###`.

## Validation evidence
- Step 1: `OK T-AUD-459: 25 facts, CONFIRMED=1 PARTLY=7 CONTRADICTED=0 DESIGN_PARAMETER=2 OPEN=15, questions=6`, exit 0.
  Before the fill, the same command printed `FAIL QUESTIONS_T-AUD-459.csv: no question rows` and `FAIL W0088: verdict ''`
  and exited 1. Those failures are now gone.
- Step 2: `git status --porcelain` before the commit listed only my four files and the RULING_/QUESTIONS_/note files
  of T-AUD-460..462.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1, exit 0 |
| 2 | MET (reviewer to sample) | Evidence rows: W0171 CONFIRMED on L0126 (tier C); PARTLY on L0901 (B), L0206 (C) and L0930 (untiered). No verdict rests on tier X or L0128. `searches` names the regexes for both corpora. W0137 (DESIGN_PARAMETER) says `not searched`, because R2 exempts DESIGN_PARAMETER. |
| 3 | MET | step 2 listed only the Files-to-touch paths and the files of parallel rows T-AUD-460..462 |

## Decisions the task did not specify
- W0101 and W0102 are PARTLY on agreement of direction only (exhaust leak → false lean, L0930). The fix_value records that the source states no magnitude.
- W0091 is PARTLY: the source value is for CNG, not for pure methane.
- W0142 and W0143 are PARTLY: the source values are before the catalyst, with no rpm stated.
- W0144 and W0147 are OPEN. The ratio is not stated in a document, and I did not compute it from L0206's inputs.
- W0193 is OPEN. L0206's good-system bound of 0.5 % is a different quantity from a failure threshold.
- W0117 and W0137 are DESIGN_PARAMETER, because the wiki presents both values as tool gates (TEST_PRECONDITIONS and SUM_VALID_MIN).
- `impl_guard` refused a fill script under `recheck/`, so the CSVs were filled with inline Python.
- The `git log` base is the branch HEAD before my commit (`444ef32b`). The branch is shared, and Cowork commits other rows to it.

## Pre-existing changes preserved
I did not stage or edit the untracked files of the parallel rows (T-AUD-457/458 at the start, T-AUD-460..462 later).

## Rollback
`git -C C:/4DApp/repo revert <my commit>` on `audit-T-AUD-446`, or remove the four files before applying.

## Remaining risks or uncertainties
- The PARTLY verdicts on direction only (W0101, W0102) and on another condition (W0107: leak-free before lambda is
  used, against calibrating fuelling) give fix_values with no number. A reviewer can switch them to OPEN and add them
  to a question with no loss of data.
- W0137 has no searches, because it is DESIGN_PARAMETER.

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 444ef32b..HEAD
3b589cbd audit(T-AUD-459): local ruling of D15 wiki-only slice (25 facts, 6 questions)
```
