# Result

## Status
completed

## Summary
Each of the 25 still-OPEN wiki-only facts of slice D25 now has a verdict in `RULING_T-AUD-469.csv`: CONFIRMED 2, PARTLY 8,
CONTRADICTED 0, DESIGN_PARAMETER 3 and OPEN 12. Every verdict comes from searches of the main and delta local-literature
corpora, or from the wiki line for DESIGN_PARAMETER. The 12 OPEN facts are grouped into 8 research questions (Q01-Q08) in
`QUESTIONS_T-AUD-469.csv`. Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-469.csv` (created by the frame, R1 fill columns filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-469.csv` (created by the frame, 8 question rows)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-469.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-469.md` (this file)

## Commands executed
- Preconditions loop: printed `checked`, with no `MISSING` line.
- First action: branch `audit-T-AUD-446`; porcelain showed only the T-AUD-466..468 parallel files; frame printed P0.
- Step 1 before the fill: exit 1 (`FAIL QUESTIONS_T-AUD-469.csv: no question rows`, `FAIL W0964: verdict ''...`).
- 44 `corpus_grep.py find` calls (main and `--corpus delta_paths_20261210.txt`) and several `show` calls. The regexes are
  in each row's `searches` cell.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- I filled the CSVs with the `csv` module, through Python scripts fed on stdin.
- Verification steps 1 and 2.

## Validation evidence
Step 1:
```
OK T-AUD-469: 25 facts, CONFIRMED=2 PARTLY=8 CONTRADICTED=0 DESIGN_PARAMETER=3 OPEN=12, questions=8
exit=0
```
The previous decisive failure (`no question rows`, empty verdicts) is absent.

Step 2 (`git status --porcelain` before the commit):
```
?? apps/wired/audit_tasks/progress_notes/T-AUD-469.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-470.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-471.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-469.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-470.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-471.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-469.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-470.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-471.csv
```
These are my paths plus the T-AUD-470/471 parallel-row files only. (The RESULT file was written after this run.)

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed P1 `OK T-AUD-469: 25 facts, CONFIRMED=2 PARTLY=8 CONTRADICTED=0 DESIGN_PARAMETER=3 OPEN=12, questions=8`, exit 0 |
| 2 | MET (pending reviewer sample) | Every non-DESIGN_PARAMETER row names its R2 regexes in `searches`. Sources: L0929, L0130, L0126, L0122, L0124, L0148 and L0206, all tier C. No PARTLY rests on tier X, and no CONFIRMED rests below tier C. Step 1 enforced the R4 tier rules and checked each quote verbatim |
| 3 | MET | Step 2 output above: only the four Files-to-touch paths and the parallel rows' files |

## Decisions the task did not specify
- W1237, W1238 and W1242 (the LambdaBand bands HEAVILY_RICH, BORDERLINE_RICH and BORDERLINE_LEAN) are DESIGN_PARAMETER.
  The wiki presents them as thresholds of the tool's own discretiser (GAS_VOCABULARY lines 188/189/193, section 4.1 and
  section 10.7), not as values true of engines. The reviewer can re-rule them OPEN if Cowork reads them as typical ranges.
- W1051 and W1052 (the masking-rule values) are not DESIGN_PARAMETER. The wiki names RULE_MASKING as the misfire
  signature (`03_five_gases_reference.md:131`), and a fault signature is excluded from DESIGN_PARAMETER.
- W1003 (stuck-closed thermostat): the wiki row maps it to cold running, so L0124 ("cold running engine") is the source,
  with the condition gap named in the note.
- W1096: L0206 gives 0.97-1.03 as the good-system guideline with a catalyst, at no stated engine speed. I ruled it
  PARTLY, not CONFIRMED.
- W0964: L0130 gives near-0 ppm NOx at idle for a healthy engine. L0929 links advanced timing to high NOx at no stated
  rpm. I ruled PARTLY on L0130 because of the condition difference.
- No throwaway script file was written: `impl_guard` refused `C:/4DApp/recheck/T-AUD-469/fill.py`, so I fed the
  scripts on stdin.

## Pre-existing changes preserved
The parallel-row files (T-AUD-466..468 at the start, which Cowork committed during the session, and T-AUD-470/471
later) were neither edited nor staged.

## Rollback
`git -C C:/4DApp/repo revert <this task's commit>` on `audit-T-AUD-446`, or `git restore`/`git rm --cached` of the four
paths before Cowork applies the slice.

## Remaining risks or uncertainties
- PARTLY on a cause list (W0967, W0999, W1003, W1006) rests on direction only: the source names the fault as a cause of
  a high or low gas, with no number.
- The 3 DESIGN_PARAMETER calls on the lambda bands depend on reading GAS_VOCABULARY as the tool's own band definitions.
- Context use was not measured: `ABSENT`.

## Branch and log
`git -C C:/4DApp/repo branch --show-current`:
```
audit-T-AUD-446
```
`git -C C:/4DApp/repo log --oneline fa8bd243..HEAD` (base `fa8bd243` = HEAD before my commit; the branch is shared, so the
T-AUD-470 commits are another parallel row's work):
```
815d7013 audit(T-AUD-469): rule D25 wiki-only slice from local literature; 8 questions
e9339453 docs(T-AUD-470): RESULT branch, log and time lines
4dff8287 audit(T-AUD-470): rule D26 slice (10 PARTLY, 6 DESIGN_PARAMETER, 9 OPEN, 5 questions)
```
This task's commits are `815d7013` and the docs commit that adds these lines. Step 1 re-run after the commit printed P1,
exit 0.
