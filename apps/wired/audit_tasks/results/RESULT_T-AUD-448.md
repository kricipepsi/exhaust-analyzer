# Result

## Status
completed

## Summary
Ruled the 25 still-OPEN facts of slice D04 from searches of the main and delta local-literature corpora:
CONFIRMED=2, PARTLY=2, CONTRADICTED=0, DESIGN_PARAMETER=1, OPEN=20. The 20 OPEN facts are grouped into 6 research
questions (Q01 VIN positions, Q02 EPA tampering rates, Q03 EPA tampering emission impacts, Q04 remap cutoff year,
Q05 O2 stuck-lean/sluggish limits, Q06 O2 heater resistance). Step 1 prints P1 with exit 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-448.csv` (created by First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-448.csv` (created by First action, filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-448.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-448.md` (this file)

## Commands executed
- Preconditions loop: printed `checked`, no MISSING.
- First action: branch `audit-T-AUD-446`; porcelain listed only T-AUD-447/449 files; `dslice.py frame` printed P0.
- `corpus_grep.py find` (main) and `--corpus $DELTA find` per fact, at most 6 per fact; regexes recorded in each `searches` cell. `corpus_grep.py show` for L0686:45, L0526:1245, L0133:44, L0564:2040, L0055:168.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- Fill: Python `csv` module on stdin, three commands (questions; 5 non-OPEN rows; 20 OPEN rows).
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-448 C:/4DApp/external_research/backlog_20261210/D04_wiki_only.csv
OK T-AUD-448: 25 facts, CONFIRMED=2 PARTLY=2 CONTRADICTED=0 DESIGN_PARAMETER=1 OPEN=20, questions=6
exit=0
```
Previous decisive failure (frame rows with empty verdicts) is absent. Step 2 (`git status --porcelain`) before the
commit listed only this row's three files and the files of parallel rows T-AUD-446 and T-AUD-450.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 above, exit 0 |
| 2 | MET (reviewer sample pending) | verdicts per R3/R4: CONFIRMED on L0715 (tier B) and L0055 (tier C); PARTLY on L0055 (C) and L0686 (untiered); DESIGN_PARAMETER on WIKI line 258; every non-DP `searches` cell holds `main: ...; delta: ...` regexes. The reviewer re-runs a sample. |
| 3 | MET | step 2 output in the progress note `## VERIFICATION GATE`: only Files to touch and parallel rows' files |

## Decisions the task did not specify
- F0846 (`< 1 drive cycle` since codes cleared) ruled DESIGN_PARAMETER: the wiki line is an enum comment that defines the tool's own state; the `>= 1` members are the complement of the same gate.
- F0827 (VE > 90 % at NA idle) not DESIGN_PARAMETER, because the wiki states it as a fact of engines; PARTLY on L0686 (untiered natural-gas HCCI model assuming 85 % at 600 rpm, 95 % at 4000 rpm), a different condition.
- F0851 (MAP 25-35 kPa) PARTLY on L0055, which states 18-22 inHg vacuum from 29.5 inHg; the fix_value converts the source's own numbers to ≈25-39 kPa absolute. If the reviewer does not accept a unit conversion, this row becomes OPEN.
- One find call can serve several facts of a family (VIN, EPA survey), so their `searches` cells repeat shared regexes.
- The questions file has 6 questions (limit 9), grouped by fault family.

## Pre-existing changes preserved
Parallel rows' untracked files (T-AUD-446, T-AUD-450 RULING/QUESTIONS/notes) were not staged or edited. Commits by
other rows on the shared branch (T-AUD-447, T-AUD-449) were not touched.

## Rollback
`git -C C:/4DApp/repo revert 0feefcba` (and the RESULT commit) on `audit-T-AUD-446`; no other file changed.

## Remaining risks or uncertainties
- The two PARTLY rows rest on a conversion (F0851) and an untiered, non-petrol model (F0827); both are recorded in their notes.
- The four LEGAL_LIMIT VIN facts stay OPEN: no tier A document on ISO 3779 exists locally.
- `context at end` in `## Time` is ABSENT: this session has no context meter.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline 240d85958cdaae1232db2ee44dbde8fa89360dab..HEAD   (base = HEAD at First action)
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
This row's commit is `0feefcba` only; the others are parallel rows' commits on the shared branch. A second commit adds
this RESULT file.
