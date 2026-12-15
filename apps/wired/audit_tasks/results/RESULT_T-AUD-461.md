# Result

## Status
completed

## Summary
All 25 still-OPEN facts of slice D17 have a verdict from searches of the main and delta corpora. The counts are PARTLY 6, DESIGN_PARAMETER 4, OPEN 15, CONFIRMED 0 and CONTRADICTED 0. The 15 OPEN facts fall into 6 research questions (Q01-Q06): the triangle sum, sampling-leak / probe occlusion, retarded cam on a MAP engine, misfire divergence, O2-sensor poisoning and the wideband Rcal example. The verdicts:
- W0280 (sum 14-16 %): PARTLY on L0526, tier B, CO + CO2 < 15 % dilution bound with no O2 term.
- W0290 (ambient 20.94 %): PARTLY on L0131, tier C, O2 about 20.9 % with no CO2.
- W0336-W0338 (upstream exhaust leak): PARTLY on L0157, tier C, Toyota: false lean, then excess fuel, direction only.
- W0339 (wideband Rcal): PARTLY on L0520, an untiered thesis that names the mechanism only.
- W0322-W0325: DESIGN_PARAMETER (code WVT thresholds and the RULE_LAMBDA_MISMATCH bands).

Notable: L0133 (tier C) gives the opposite direction for silicon O2-sensor poisoning (lean mixture delivered). This is recorded in Q05 for the research prompt.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-461.csv` (created by First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-461.csv` (created by First action, 6 rows)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-461.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-461.md`

## Commands executed
- Preconditions loop (printed `checked`, no `MISSING`); First action (P0 printed, exit 0).
- Red run of step 1 before filling (exit 1, `no question rows`, empty verdicts).
- `corpus_grep.py find` (main and `--corpus delta_paths_20261210.txt`) and `show` for L0156, L0526, L0131, L0133, L0157 and L0520. The regexes for each fact are in the `searches` column.
- `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv` for the tiers.
- CSV fill with Python `csv` (stdin), then Verification steps 1 and 2.

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-461 C:/4DApp/external_research/backlog_20261210/D17_wiki_only.csv
OK T-AUD-461: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=4 OPEN=15, questions=6
exit=0
```
The decisive earlier failure (`FAIL QUESTIONS_T-AUD-461.csv: no question rows`, `verdict '' not one of [...]`) is absent.
Step 2 (`git status --porcelain`, before commit): only the four T-AUD-461 files and the files of parallel rows T-AUD-460 and T-AUD-462.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 `OK T-AUD-461: 25 facts, ... questions=6`, exit 0 |
| 2 | MET (pending reviewer sample) | each verdict follows R3/R4, and every non-DESIGN_PARAMETER row has `searches` as `main: ...; delta: ...`; quotes were read by line number from L0526:3022, L0131:24, L0157:268 and L0520:2554, and wiki lines 150, 158 and 159 |
| 3 | MET | step 2 lists only Files-to-touch paths plus parallel rows' files (see note VERIFICATION GATE) |

## Decisions the task did not specify
- W0322/W0323 and W0324/W0325 are DESIGN_PARAMETER: the wiki presents them as the current code's WVT thresholds and as the tool's λ-mismatch bands.
- PARTLY was used for "same direction, no number" evidence (W0336-W0339). W0337's 20 % fuel-economy loss is treated as a different quantity from ~5 % enrichment (R3: a different quantity is never CONTRADICTED).
- W0333 is OPEN, not CONTRADICTED: L0133 opposes the direction but gives no Δλ, which is the fact's quantity.
- Facts in one group list the same regexes in `searches` (the searches were shared).
- The fill ran from stdin heredocs: `impl_guard` refused a throwaway script under `C:/4DApp/recheck/`.

## Pre-existing changes preserved
The untracked files of the parallel rows (T-AUD-458..460, T-AUD-462) were not touched or staged.

## Rollback
`git -C C:/4DApp/repo revert <T-AUD-461 commit>` on `audit-T-AUD-446`. Before the commit: delete the four untracked files.

## Remaining risks or uncertainties
- A reviewer may prefer OPEN over direction-only PARTLY for W0336-W0339. The evidence is in each note, and the change is a cell edit.
- L0520 is untiered. A tier X ruling later would make W0339 fail R4.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 738ff40c..HEAD
<this RESULT commit>
95e30f53 audit(T-AUD-461): D17 local ruling (25 facts) and questions
4da6b485 data(T-AUD-460): rule D16 slice facts from local literature
```
Base `738ff40c` was HEAD when work began. `4da6b485` is the parallel row T-AUD-460's commit on the shared branch, not this task's commit. This task's commits are `95e30f53` and the follow-up that adds this section. After the commit, step 1 still prints P1 (exit 0, 2026-12-10T23:44:47Z).
