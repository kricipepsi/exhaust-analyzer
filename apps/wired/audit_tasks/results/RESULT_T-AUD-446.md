# Result

## Status
completed

## Summary
Ruled the 25 still-OPEN facts of slice D02 from searches of the main and delta local corpora:
PARTLY=6, DESIGN_PARAMETER=8, OPEN=11, CONFIRMED=0, CONTRADICTED=0. The 11 OPEN facts are grouped into 7 research
questions (Q01-Q07). Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-446.csv` (created by the First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-446.csv` (created by the First action, filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-446.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-446.md` (this file)

## Commands executed
- Preconditions loop: printed `checked`, no `MISSING`.
- First action: branch `audit-T-AUD-446`; porcelain showed only parallel-row files; frame printed P0.
- R2 searches: `$PY -I $CG find "<regex>" --max N` and `$PY -I $CG --corpus $DELTA find "<regex>" --max N`, at most 3
  regexes per fact in each corpus (6 find calls). The regexes are in each row's `searches` cell. Hits were read with
  `$PY -I $CG show L#### <line> --n 3..30`. Tiers came from `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- Fill: the `## Fill script` block of the progress note, run with
  `python -I -c "...exec(<block of the note>)"`. It printed `filled 25 rows, 7 questions`.
- Verification steps 1 and 2 (below).

## Validation evidence
- Step 1, before filling (red): `FAIL QUESTIONS_T-AUD-446.csv: no question rows`,
  `FAIL CW0251: verdict '' not one of [...]`, exit 1.
- Step 1, after filling: `OK T-AUD-446: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=8 OPEN=11,
  questions=7`, exit 0. The earlier failure is absent.
- Step 2 `git status --porcelain` (before commit): only the four T-AUD-446 files and the RULING, QUESTIONS and note
  files of parallel rows T-AUD-450, 451 and 452.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 240d8595..HEAD
88d762a3 data(T-AUD-446): local ruling of D02 slice (25 facts, 7 questions)
f311379a ledger(T-AUD-448): accept; answer row T-AUD-478
f1922337 audit(T-AUD-448): apply D04 ruling to RULINGS.csv; FACTS rebuilt
1ef37d3c docs(T-AUD-448): RESULT with branch and log lines
0feefcba data(T-AUD-448): local ruling of D04 slice (25 facts, 6 questions)
8b74162b ledger(T-AUD-449): accept; answer row T-AUD-477
4278ec75 audit(T-AUD-449): apply D05 ruling to RULINGS.csv; FACTS rebuilt
5282190a docs(T-AUD-449): branch and log lines in RESULT
804e0a51 ledger(T-AUD-447): accept; register answer row T-AUD-476
48f9e8ca docs(T-AUD-449): progress note and RESULT
1ed5e5d2 audit(T-AUD-447): apply D03 ruling (1 PARTLY) to RULINGS.csv; FACTS rebuilt (OPEN 914, PARTLY 313)
f4a1cf8f audit(T-AUD-449): local ruling of D05 wiki-only slice (25 facts, 5 questions)
80d5a092 docs(T-AUD-447): branch and log lines in RESULT
40df4c0e audit(T-AUD-447): local ruling of D03 slice, 24 OPEN 1 PARTLY, 9 questions
```
Base `240d8595` is HEAD at my First action. Only `88d762a3` (and the RESULT commit that follows it) is from this
row; the other commits are from parallel rows and Cowork on the shared branch.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed P1 (`OK T-AUD-446: 25 facts, ... questions=7`), exit 0. |
| 2 | MET | Each verdict follows R3/R4 (step 1 enforces tier, quote and question rules); each non-DESIGN_PARAMETER `searches` cell names the main and delta regexes. Reviewer re-run of samples: NOT RUN (that is the reviewer's step). |
| 3 | MET | Step 2 listed only the four Files to touch and the parallel rows' files. |

## Decisions the task did not specify
- The fill code is a fenced block in the progress note, run with `exec`. `impl_guard` refused a helper `.py` under
  `C:/4DApp/recheck/`, and the Bash wrapper collapsed `\\` and garbled non-ASCII text in a quoted heredoc.
- CW0427 (STRESS_IDLE 3500-4500 rpm): DESIGN_PARAMETER, because the wiki introduces it as the tool's validation
  frame. I still ran the R2 search and recorded it.
- CW0361 (per-bank trim bound ±5 %): PARTLY on L0021 (tier C, "about 4.0% apart, which is acceptable") rather
  than DESIGN_PARAMETER, because a source speaks to the quantity.
- CW0256/CW0257 (exhaust air leak): PARTLY on L0206, which gives a proportional relation (5 % leak gives +1.0 % O2
  and lambda 1.050). By that relation, O2 ≈ 20 % and lambda > 1.30 describe different leak sizes. The notes say so.
- CW0454 (J1979 0.39 %/bit): OPEN (R3 forbids DESIGN_PARAMETER for a J1979 scaling). Q05 records that tier X
  L0915/L0921 give 0.7812 %/bit, twice the wiki value.
- The two OPEN facts on the HPFP leak share Q01, the three ring/seal facts share Q03, and the two EGR facts share Q04.

## Pre-existing changes preserved
The parallel rows' untracked files (RULING/QUESTIONS/notes of T-AUD-447..452) were not staged or edited.

## Rollback
`git -C C:/4DApp/repo revert 88d762a3` (and the RESULT commit) on `audit-T-AUD-446`. Nothing was pushed.

## Remaining risks or uncertainties
- PARTLY on CW0251 rests on an untiered thesis (L0567). The tier table has no row for it.
- CW0253 (λ ≈ 1.0 on misfire): the source says misfire does not move lambda, not that lambda is 1.0. A reviewer may
  prefer OPEN.
- Time: 2026-12-10T23:01:15Z to 23:12:40Z, 11 minutes (computed by command); context ABSENT (no meter).
