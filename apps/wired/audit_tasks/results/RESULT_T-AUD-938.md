# Result

## Status
completed

## Summary
T-AUD-938 audited the 28 v6 cases of slice S01 for viability. Verdict counts: **VIABLE 0, FIX 0, DROP 28**.
`slices/S01.csv` therefore holds only the v7 header (69 v6 columns + 6 SPEC (a) columns).

The common cause: all 28 rows carry OBD live data with a blank `rpm` (`O_REQUIRED=FAIL` 28/28). T-AUD-845 rejects such
a frame, and no source document states an rpm, so no FIX can supply it from a source. Each case also has its own
reason:
- The 17 CSV-* rows come from `casesextra/diagnoseecu.md:509-533`, an uncited assistant-written CSV that is
  own-wiki-derived (0 URLs). It is not mapped in SPEC (f).
- REAL-001/002/003 are cranking samples with gas outside the lab bounds (T-AUD-852, T-AUD-831). REAL-003 is also
  cold-start.
- In REAL-004/005 and MECH-001/004, the row contradicts its `cases_petrol.html` card or adds values the card does not
  state.
- MECH-002/003/005/006 have no source document. MECH-005 is also cold-start.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S01.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S01.csv` (created, header only, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-938.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-938.md` (this file, commit 2)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current`, `git rev-parse --short HEAD` (`53eadc15`).
- Preconditions loop: `checked` only.
- `check_case.py` on the v6 CSV (Verification step 1). A python `csv` read of the 28 v6 rows to get the fields and the
  rpm count.
- `grep -rlF` / `grep -rlE` (excluding `*.csv*`, `*.cvs`) under `D:/4DLab/TestSuite`, `D:/4DLab/library` and
  `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra`, for the case ids, fault names and descriptions.
- `sed`/`grep -n` reads of the `cases_petrol.html` cards (MECH_001, MECH_003, MECH_004, REAL_001..005),
  `cases_library_v2.html` MECH cards, `diagnoseecu.md:480-545`, `ADDcasesforcvs.md`.
- Verification steps 1-4 (below).

## Validation evidence
Run from `C:/4DApp/repo`, 2026-12-15T13:47:25Z:
- Step 1: the 28 check lines (read in full at base; the v6 file is read-only), then `28`.
- Step 2: base `S01.md missing` (exit 1) → after `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0` (exit 0).
- Step 3: `0`, `exit 0`. There is no data row. The task text says "no output" for a header-only CSV, but the command
  prints `0` (note A4).
- Step 4: after commit 2, only parallel-row files: `progress_notes/T-AUD-939.md`, `progress_notes/T-AUD-940.md`,
  `testcsv_v7/slices/S02.md` (not mine, left alone).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states above. |
| 2 | MET | `git show --stat 51301042` → `slices/S01.csv`, `slices/S01.md`. `git show --stat e735e120` → `progress_notes/T-AUD-938.md`, `results/RESULT_T-AUD-938.md`. The parallel rows T-AUD-939/940 commit to the same branch, so `53eadc15..HEAD` also holds their commits (997fa3f2, 18e1eee5, e4bfa143). Those are not this row's. |

## Decisions the task did not specify
- `diagnoseecu.md` trust class: SPEC (f) does not map it. I classed it `own-wiki-derived` (0 URLs, no works-cited
  list, AI prompt at line 543) (note A1).
- MECH-002/003/005/006: `source_path` is `none found` and `source_trust` is `-`, because no document holds these rows
  (note A2). An id match in `cases_library_v2.html` (`MECH_00n`) is a different fault and was not taken as the source.
- R3 step 3 (wiki range check) was not run per case. Each case was already DROP at steps 1-2 for a reason that no wiki
  range can reverse (note A3).
- `rulings` column: the full SPEC (d) ruling list of each case, as `T-AUD-` ids.

## Findings
- F1. All 28 S01 rows (and maybe most of v6) carry OBD live data with no `rpm`. Under T-AUD-845 these frames are
  rejected. A v7 that keeps OBD-based cases needs a source that states rpm, or a ruling on how an author may set the
  idle rpm.
- F2. v6 rows hold OBD values that their source does not state. REAL-001..005 have `obd_lambda=0.0` and
  `stft/ltft=0.0`, and REAL-002/004/005 have `ect=80` and `Closed_Loop`, but the cards give gas only. The
  `expected_perception_gap=True` of REAL-001..005 rests on `obd_lambda=0.0`. The CSV-* rows have `ect=80` and
  `Closed_Loop`, which `diagnoseecu.md` does not state.
- F3. v6 changed source values without a recorded source. CSV-016 `lambda_analyser` is 1.271 but the source has 1.20.
  CSV-100 is 0.75 but the source has 0.70.
- F4. REAL-004 `dtcs=P0401` (EGR flow insufficient) is the opposite of the card's EGR stuck open. REAL-005 values are a
  load sample (`cases_petrol.html:2039`), but v6 stores them as idle.
- F5. MECH-001 gas (CO₂ 13.5, O₂ 1.2) is outside its own card's ranges (`cases_petrol.html:1354,1356,1362`).

## Pre-existing changes preserved
None existed at base (`git status --porcelain` empty). The parallel-row files that appeared during the run
(`T-AUD-939.md`, `T-AUD-940.md`, `slices/S02.md`) were not touched or staged.

## Rollback
`git -C C:/4DApp/repo revert <commit2> <commit1>` on the task branch, or drop the two commits before merge. Nothing
outside the four paths changed.

## Remaining risks or uncertainties
- DROP for 28 of 28 is strict. If Cowork rules that an author may add a stated idle rpm (F1), some CSV-* cases could
  become FIX. Even then, they would still need a primary-cited second source.
- The `## Time` minutes come from the `date -u` readings. The total is 7 minutes against an expected 40.

## Branch and log
`git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 53eadc15..HEAD` after commit 2 (the shared branch holds the parallel rows' commits too):
```
e735e120 docs(T-AUD-938): progress note and RESULT
e4bfa143 docs(T-AUD-940): progress note and RESULT for S03 viability
18e1eee5 audit(T-AUD-939): S02 viability verdicts (28 DROP) and header-only v7 CSV
51301042 audit(T-AUD-938): S01 viability verdicts (28 DROP) and header-only S01.csv
997fa3f2 audit(T-AUD-940): S03 viability verdicts (28 DROP) and header-only S03.csv
```
This row's commits: `51301042`, `e735e120`, and a third commit that corrects this RESULT's Criterion 2 evidence and
this log. All are on `audit-T-AUD-fixes-20261211`.
