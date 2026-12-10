# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of slice D12 (misfire, EGR, EVAP and five-gas signature facts from `labs/dtclab/wiki/06-10`) from the two local corpora. Result: CONFIRMED=2, PARTLY=4, CONTRADICTED=0, DESIGN_PARAMETER=0, OPEN=19. I grouped the 19 OPEN facts into 8 research questions. Every verdict other than OPEN rests on one tier C petrol trade source: MOTOR Magazine "5-Gas Analysis" (L0148) or the Walker Exhaust five-gas chart (L0929). The wiki cites Denton §5.3.9 for the misfire-monitor and EVAP figures, but the corpus holds only Denton's front matter (L0018/L0019). The five LEGAL_LIMIT facts therefore stay OPEN. The only local text that states the ±375 rpm / ±20 % load window is L0915, which is tier X.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-456.csv` (CREATE: First action frame, then R1-R5 columns)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-456.csv` (CREATE: First action header, then Q01-Q08)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-456.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-456.md` (CREATE, this file)

## Commands executed
- Preconditions loop: printed `checked`, no `MISSING`.
- First action: `audit-T-AUD-446`; status showed only T-AUD-451/454/455 files; `wrote RULING_T-AUD-456.csv (25 facts) and QUESTIONS_T-AUD-456.csv (header only)` (P0).
- Step 1 before filling: `FAIL QUESTIONS_T-AUD-456.csv: no question rows` plus one `verdict ''` FAIL per row, exit 1.
- About 40 `$PY -I $CG find ... --max 20` calls (main and `--corpus $DELTA`). Each row's `searches` cell lists its regexes. `$CG show` read L0148, L0154, L0579, L0127 and L0929. Tiers came from `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- Four `C:/4DApp/.venv/Scripts/python.exe -I -` stdin runs read each CSV, updated it and wrote it back with `csv.DictWriter`.
- Verification steps 1 and 2, as shown below.

## Validation evidence
Step 1:
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-456 C:/4DApp/external_research/backlog_20261210/D12_wiki_only.csv
OK T-AUD-456: 25 facts, CONFIRMED=2 PARTLY=4 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=19, questions=8
exit=0
```
The earlier decisive failure (`no question rows` and the empty-verdict FAIL lines, exit 1) does not appear.

Step 2 (`git status --porcelain`, before the commit): only the T-AUD-456 note, RULING and QUESTIONS files, plus the T-AUD-457/458 note, RULING and QUESTIONS files of the parallel rows. No tracked file was modified.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline b79f8702..HEAD
937f5a96 docs(T-AUD-456): RESULT
204c7a11 data(T-AUD-456): local ruling of D12 slice (2 CONFIRMED, 4 PARTLY, 19 OPEN, 8 questions)
0a6706a9 ledger(T-AUD-455): accept; answer row T-AUD-485
650644fa audit(T-AUD-455): apply D11 ruling to RULINGS.csv; FACTS rebuilt
```
Base `b79f8702` is the branch HEAD at my start (`docs(T-AUD-455): RESULT`). Cowork made the two T-AUD-455 commits on the shared branch while I worked; they are not mine. My commits are 204c7a11 and 937f5a96, plus the commit that fixes this log block. All are on `audit-T-AUD-446`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints P1 `OK T-AUD-456: 25 facts, CONFIRMED=2 PARTLY=4 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=19, questions=8`, exit 0 |
| 2 | MET, with one deviation for the reviewer | Verdicts follow R3/R4: CONFIRMED and PARTLY rest only on tier C petrol sources; LEGAL_LIMIT facts are OPEN for lack of a tier A source; no L0128 and no 4D rule text. Every `searches` cell names its main and delta regexes. Deviation: the slice-wide `Denton` find pair is listed only under TW0308/TW0309. Counted strictly, TW0306/TW0307/TW0358/TW0360 had 7 find calls each, one over R2's cap of 6 (see note, Assumptions worked past). Reviewer sample re-run: NOT RUN (Cowork's step) |
| 3 | MET | Step 2 lists only my files and the T-AUD-457/458 parallel-row files |

## Decisions the task did not specify
- TW0317 is CONFIRMED. The wiki gives ≈5.25 % (25 % × 21 %); MOTOR gives "about 5%" (25 % × 20 %). These are equal after rounding (R3).
- TW0433 (21 %/N) is PARTLY, because the source's constant is 20 %. Fix_value: about 20 %/N.
- TW0443 is PARTLY, not CONTRADICTED. Walker's 0.1-0.45 % CO is an idle reading, and the wiki's post-cat column names no engine speed, so I could not show the same condition.
- TW0426 is PARTLY. MOTOR gives O2 of about 0.5 % when rich, from a chart against air/fuel ratio. The wiki gives ≈0 % at the tailpipe with a catalyst, so the condition differs.
- TW0431 is PARTLY. MOTOR gives a typical 2000 ppm HC per misfiring cylinder. This is the same direction as the wiki's > 500 ppm bound, but it is a typical value, not a threshold.
- I grouped the questions by fault family into 8 questions (cap 9).
- The CSVs are written with `csv.DictWriter`'s default CRLF line ends. `git add` warned that it will store them as LF. Step 1 reads them correctly.

## Pre-existing changes preserved
The T-AUD-457/458 untracked files (RULING, QUESTIONS and notes) are untouched and unstaged. I did not touch the T-AUD-451/454/455 files that were untracked at my start (later commits on the branch include T-AUD-455).

## Rollback
`git -C repo revert 204c7a11` (and the RESULT commit), done on `audit-T-AUD-446` only.

## Remaining risks or uncertainties
- TW0317 CONFIRMED depends on the rounding reading. A strict reviewer could rule it PARTLY with fix_value about 5 %.
- R2 cap: four facts are one find call over the cap, because of the shared Denton search (recorded above).
- Context percentage is not exposed: ABSENT. Wall-clock time was 10 min by `date -u` (expected 35 min).
