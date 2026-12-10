# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of wiki-only slice D18 from searches of the main and delta local-literature corpora:
11 PARTLY and 14 OPEN. There is no CONFIRMED, CONTRADICTED or DESIGN_PARAMETER row. The 14 OPEN facts are grouped
into 6 research questions:
- Q01: ECU-vs-tailpipe Δλ per fault.
- Q02: the ±0.08 analyser-vs-ECU lambda tolerance.
- Q03: the lean-mixture HC ceiling.
- Q04: NOx during misfire.
- Q05: the triangle-sum values for rich misfire and air leak.
- Q06: the tailpipe HC/CO that marks an overwhelmed catalyst.

Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-462.csv` (CREATE: frame by First action, fill R1-R5)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-462.csv` (CREATE: 6 questions, R6)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-462.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-462.md` (CREATE, this file)

## Commands executed
- Preconditions loop → `checked`, no `MISSING`.
- First action → `audit-T-AUD-446`, status listed only T-AUD-459..461 parallel files, then
  `wrote RULING_T-AUD-462.csv (25 facts) and QUESTIONS_T-AUD-462.csv (header only)` (P0).
- About 30 `corpus_grep.py find` calls, each in both corpora (main and `--corpus delta_paths_20261210.txt`).
  The exact regexes are in each row's `searches`. `show`/`sed` reads: L0702:3414, L0929:1-49, L0635:80, L0869:312,
  L0134:95-125, L0206:80-129, L0148 numeric lines, L0157:190-205, L0697:1270-1289.
- CSV fills: Python `csv` DictReader/DictWriter, sent on stdin (see Decisions).
- Step 1 and step 2 of Verification (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-462 C:/4DApp/external_research/backlog_20261210/D18_wiki_only.csv ; echo exit=$?
OK T-AUD-462: 25 facts, CONFIRMED=0 PARTLY=11 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=14, questions=6
exit=0
```
I ran it again after the data commit and got the same line and exit 0. The previous decisive failure (an empty frame:
no verdicts and a header-only QUESTIONS file) is absent.

Step 2 (`git status --porcelain`), before the data commit:
```
?? apps/wired/audit_tasks/progress_notes/T-AUD-462.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-463.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-465.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-462.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-463.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-464.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-465.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-462.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-463.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-464.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-465.csv
```
This shows only my paths and parallel rows' files (T-AUD-463..465).

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline 5ccabe0e..HEAD   (5ccabe0e = branch HEAD before this row's first commit)
e7918c8b data(T-AUD-462): local ruling of D18 slice (11 PARTLY, 14 OPEN, 6 questions)
```
The RESULT commit follows as `docs(T-AUD-462): RESULT`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK T-AUD-462: 25 facts, CONFIRMED=0 PARTLY=11 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=14, questions=6`, exit 0 |
| 2 | MET (pending the reviewer's sample) | Every `searches` cell holds `main: …; delta: …`, and I ran each regex in both corpora this session (at most 3 regexes per fact, so at most 6 `find` calls). The PARTLY rows rest on tier B/C petrol documents (L0134, L0148, L0206, L0929), never tier X or L0128. Step 1 verified the quotes verbatim. |
| 3 | MET | step 2 output above: only this row's four paths (RESULT written afterwards) and parallel rows' files |

## Decisions the task did not specify
- **W0345 (±0.08) is OPEN, not DESIGN_PARAMETER.** Wiki line 180 says the band "is normal", so it presents the band
  as true of analysers and ECUs. R3 bars DESIGN_PARAMETER in that case.
- **Direction-only statements are PARTLY.** This covers "high O2", "CO2 = Low", "low CO" with no figure (R3: "same
  direction"). Each such row has `fix_value` "… (no figure stated)".
- **Direction-only statements that disagree with the wiki go to OPEN.** L0206 gives HC High for a lean mixture against
  W0412. L0157 says misfire raises NOx, against W0420. Both conflicts are named in `why_suspect`.
- **The "triangle sum" is read as CO + CO2 + O2** (wiki 4.13). On that reading, L0526's CO + CO2 < 15 % dilution floor
  is a different quantity, so W0434 and W0437 are OPEN and L0526 is a near-miss.
- **W0407 is PARTLY, not CONFIRMED.** L0206 gives the same 0.97-1.03 band for a "good system with catalyst" but states
  no engine speed. L0869 (tier B) gives it only at 2500-3000 rpm.
- **The CSVs were filled by Python code sent on stdin, not from a script file.** `impl_guard` refused a script file
  under `C:/4DApp/recheck/t462/` because it is outside Files to touch.

## Pre-existing changes preserved
I did not touch, stage or commit the parallel rows' untracked files: T-AUD-459..461 at start (Cowork committed them
during the session) and T-AUD-463..465.

## Rollback
To undo the data commit, revert it on the task branch: `git -C C:/4DApp/repo revert e7918c8b`. Revert the RESULT
commit the same way.

## Remaining risks or uncertainties
- **Weak PARTLY rows.** Six rows rest on qualitative direction statements (W0409, W0414, W0415, W0424, W0425, W0431).
  A reviewer could prefer OPEN for these. That change is a verdict edit only.
- **W0413 and W0427 rest on MOTOR's engine-out curve**, not on tailpipe values with a catalyst. The note on each row
  names the condition difference.
- **Throwaway file outside the clone.** A bash heredoc wrote `C:/4DApp/recheck/t462/s.sh` before the guard refusal.
  It is a search wrapper around `corpus_grep.py` on both corpora. I left it for Cowork to remove or keep.
- **Time.** The measured time is 8 minutes (23:39:44Z → 23:47:58Z, `date +%s`). Context at end is ABSENT (no meter).
