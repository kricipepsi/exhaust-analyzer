# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of slice D21 after searching both local corpora (main and delta). No local document states any of the 25 values for the same quantity under the same condition. Every topical hit is tier X (no number, or a different quantity) or a word match only. So all 25 are `OPEN`, grouped into 8 research questions (Q01-Q08) by fault family. Finding for review: the head-gasket oil-breach field case (06a:107, 06b:109) gives NOx 38 ppm and HC 440 ppm at 2500 rpm. Both fall outside the wiki's own COOLANT_LEAK_INTERNAL band that the case routes to (NOx < 30 ppm at both rpm, HC 200-400 ppm). This is recorded in Q02/Q06 `why_suspect`.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-465.csv` (CREATE: frame by `dslice.py frame`, fill columns by the `csv` module)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-465.csv` (CREATE: 8 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-465.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-465.md` (CREATE, this file)

## Commands executed
- Preconditions loop → `checked`, no MISSING.
- First action → `audit-T-AUD-446`; porcelain showed only T-AUD-462/463/464 files; `wrote RULING_T-AUD-465.csv (25 facts) and QUESTIONS_T-AUD-465.csv (header only)` (P0).
- Red check before fill: `dslice.py check ...` → `FAIL ... no question rows`, `FAIL W0620: verdict '' ...`, exit 1.
- `corpus_grep.py find` (main and `--corpus delta_paths_20261210.txt`) with the regexes listed per row in `searches`; `show L0010 190 --n 45`, `show L0152 1 --n 40`; tier lookups `grep -h "^L0152," source_tiers/TIERS_T-AUD-*.csv` (also L0145, L0010, L0913, L0917, all tier X).
- Fill: two `python -I -` stdin scripts using `csv.DictReader`/`DictWriter`.
- Verification steps 1 and 2 (below).

## Validation evidence
Step 1:
```
OK T-AUD-465: 25 facts, CONFIRMED=0 PARTLY=0 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=25, questions=8
exit=0
```
The previous decisive failure (`FAIL QUESTIONS_T-AUD-465.csv: no question rows`, empty verdicts, exit 1) is gone.
Step 2 (`git status --porcelain`, before my commit): only `??` lines for T-AUD-463/464/465/466 progress notes, RULING and QUESTIONS files. The T-AUD-465 files are mine; the others belong to parallel rows and were not touched.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 `OK T-AUD-465: 25 facts, ... OPEN=25, questions=8`, exit 0 |
| 2 | MET | all 25 rows OPEN with empty local_id/quote/values (R4); each `searches` cell names its regexes as `main: ...; delta: ...` (at most 3 regexes × 2 corpora = 6 finds); the sample can be re-run with `corpus_grep.py find "<regex>" --max 20` |
| 3 | MET | step 2 lists only the Files-to-touch paths and the parallel rows' files (T-AUD-463/464/466) |

## Decisions the task did not specify
- `searches` format: each regex is written once in both the `main:` and `delta:` lists, because every regex was run in both corpora.
- Tier X documents that come near the fact (L0010 PCV fuel trims, L0152 "O2 spikes" for a blown head gasket, L0145, the L0919/L0923/L0925 compilations) are named only in `why_suspect`, because R4 bars PARTLY on tier X.
- Field-case values (06a:106-108) are treated as engine signatures the wiki presents as true, not as the tool's own choices, so DESIGN_PARAMETER was not used.
- Grouping: turbo-seal rows W0653 (trims) and W0662 (CO ~0) join the turbo field case in Q03; valve-stem seals (Q04) and worn-engine trims (Q05) stay separate questions.

## Pre-existing changes preserved
The parallel rows' untracked files (T-AUD-463/464/466 notes, RULING and QUESTIONS CSVs) were not edited or staged.

## Rollback
`git -C C:/4DApp/repo revert f2ddf0fa` plus the RESULT commit on `audit-T-AUD-446` (or `git restore`/remove of the four T-AUD-465 files before apply).

## Remaining risks or uncertainties
- The corpora were searched with at most 3 regexes per fact. A document that states one of these values with different wording (for example "hydrocarbons of 340 parts per million") could have been missed.
- Git warns that CRLF will become LF in the two CSVs on the next checkout. `dslice.py check` passed on the file as written.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 5ccabe0e..HEAD
f2ddf0fa audit(T-AUD-465): rule D21 slice (25 facts OPEN, 8 questions)
18304854 ledger(T-AUD-475): done; answer row T-AUD-493
0d11a42a audit(T-AUD-475): re-rule 7 CONFIRMED rulings citing tier X (5 PARTLY on tier D S012, 1 OPEN, 1 kept on S036)
0d576ae6 ledger(T-AUD-462): accept; answer row T-AUD-492
db5cd569 audit(T-AUD-462): apply D18 ruling to RULINGS.csv; FACTS rebuilt
50e8bcb3 docs(T-AUD-462): RESULT
e7918c8b data(T-AUD-462): local ruling of D18 slice (11 PARTLY, 14 OPEN, 6 questions)
```
Base 5ccabe0e was HEAD at the First action. The branch is shared by T-AUD-446..473, so the commits other than f2ddf0fa belong to other rows and to Cowork. This task's commits are f2ddf0fa and the RESULT commit that follows it (`docs(T-AUD-465): RESULT`), both on `audit-T-AUD-446`.
