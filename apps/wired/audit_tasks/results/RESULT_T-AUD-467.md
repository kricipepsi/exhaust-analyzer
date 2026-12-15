# Result

## Status
completed

## Summary
Ruled the 25 still-OPEN facts of wiki-only slice D23 after searching both local corpora: 2 CONFIRMED, 3 PARTLY, 0 CONTRADICTED, 0 DESIGN_PARAMETER and 20 OPEN. The 20 OPEN facts are grouped into 8 research questions (Q01-Q08).
- CONFIRMED on L0148 (MOTOR, tier C): W0867 (no air pump: about 2 % maximum CO drop across the cat) and W0870 (with air pump: 8 → 0.1 % CO).
- PARTLY: W0869 on L0148 (one 8 → 0.10 % test, not stated as a maximum). W0856 and W0864 on L0526 (Chalmers MSc thesis, tier B): typical after-cat O2 0.1 % and rich-mix after-cat CO 1.8 % at λ 0.96.
- The wiki 07 catalyst combustion-efficiency table matches only L0150, which is tier X, so those five facts stay OPEN (Q07).

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-467.csv` (created by frame, filled with Python csv)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-467.csv` (created by frame, filled with Python csv)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-467.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-467.md`

## Commands executed
- Preconditions loop → `checked`, no MISSING.
- First action: `dslice.py frame T-AUD-467 .../D23_wiki_only.csv` → `wrote RULING_T-AUD-467.csv (25 facts) and QUESTIONS_T-AUD-467.csv (header only)` (P0).
- `corpus_grep.py find` (main and `--corpus $DELTA`) and `show` per fact family. The regexes are in each row's `searches` cell. Reads: L0150:92, L0148:15, L0010:121, L0526:3005 and 3034, L0156:165, L0203:1, L0158:340, L0122:20, L0861:1340.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv` for L0010, L0116, L0122, L0124, L0132, L0148, L0150, L0152, L0156, L0157, L0158, L0203, L0209, L0526.
- Fill: four short `python -` heredoc passes with the `csv` module.
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-467 C:/4DApp/external_research/backlog_20261210/D23_wiki_only.csv
OK T-AUD-467: 25 facts, CONFIRMED=2 PARTLY=3 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=20, questions=8
exit 0
```
The previous decisive failure is absent. On the empty frame, step 1 printed `FAIL QUESTIONS_T-AUD-467.csv: no question rows` and `FAIL W0757: verdict '' not one of [...]` and exited 1.

Step 2 (`git status --porcelain`, before my commit) listed only `T-AUD-467` files (note, RULING, QUESTIONS) and the parallel rows' files for T-AUD-468, T-AUD-469 and T-AUD-470 (their notes, RULING and QUESTIONS).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 `OK T-AUD-467: 25 facts, CONFIRMED=2 PARTLY=3 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=20, questions=8`, exit 0 |
| 2 | MET (reviewer sample pending) | verdicts rest on tier B/C (L0526 B, L0148 C), none NON-PETROL; each `searches` cell holds `main: ...; delta: ...`, at most 6 find calls per fact; quotes pass step 1's verbatim check |
| 3 | MET | step 2 listed only the four kinds of T-AUD-467 file and the parallel rows' T-AUD-468..470 files |

## Decisions the task did not specify
- W0789 (triangle sum CO+CO2+O2 > 16 or < 14): L0526 (tier B) has CO+CO2 < 15 % vol as a dilution-correction trigger. That is a different sum, so I ruled OPEN rather than PARTLY and put it into the Q03 `why_suspect`.
- Evidence that gives a direction only, with no number, is ruled OPEN, not PARTLY. Example: L0122 (tier C) says "ruptured fuel pressure regulator diaphragm" causes high CO, with no %. This matches the accepted sibling rows, which always carry a numeric fix_value.
- I read `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` as the vacuum-referenced fuel pressure regulator, because the wiki line says "unmetered fuel".
- W0869 "up to 8 %" is PARTLY, not CONFIRMED: the source shows one shop test and does not state a maximum.
- W0868 and W0870 are "examples", but the wiki presents them as expected catalyst behaviour, not as the tool's own choice, so they are not DESIGN_PARAMETER.
- The L0526 quotes come from the text extract `recheck/scratch/locallit/text/6af0bb72.txt`, which is the corpus path for L0526 (R5).

## Pre-existing changes preserved
- At baseline: ` M apps/wired/audit_tasks/PROGRESS.md`, `?? reviews/REVIEW_T-AUD-465.md`, and the files of the T-AUD-463 and T-AUD-466 rows. Cowork committed these during my session (HEAD moved from 9c7efc1 to 65d2d2ad). I did not touch them.
- I did not touch or stage the parallel rows T-AUD-468..470.

## Rollback
On branch `audit-T-AUD-446`: `git revert <my commit>`, or before the commit `git restore`/delete of the four paths above.

## Remaining risks or uncertainties
- The L0526 Table A-2/A-3 text extract has misaligned columns (A-3 prints the O2 value on a separate line). The rows I quote (After catalyst 0.2/12/15.3/0.1/1.00 and 1.8/90/13.9/0.0/0.96) are internally consistent with their headers.
- The `db_export` corpora (L0913-L0928) return whole-page lines. I searched them but read none of them in full.
- Process incidents (no data effect):
  - A long heredoc was cut by the shell wrapper. Nothing was written.
  - One typo'd `dslice.py frame T-AUD-467X` call printed only its usage line and wrote nothing.
  - impl_guard refused a helper-script Write outside the write scope.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 65d2d2ad..HEAD
820387d1 audit(T-AUD-467): rule D23 wiki-only slice (25 facts) and group OPEN facts into 8 questions
```
Base 65d2d2ad is the branch HEAD when I committed (Cowork accepted T-AUD-466 during my session). This RESULT edit is the second commit.
