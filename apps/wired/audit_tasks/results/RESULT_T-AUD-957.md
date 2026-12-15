# Result

T-AUD-957 — S01 re-audit under SPEC (g) (28 v6 cases, CSV-001 .. MECH-006). Progress note:
`repo/apps/wired/audit_tasks/progress_notes/T-AUD-957.md`.

## Status
completed

## Summary
Re-audited the 28 S01 cases under SPEC (g) (R-IDLE, R-STATE, R-OBD-PARTIAL, R-WIKI). **Verdict counts: 0 VIABLE,
4 FIX, 24 DROP** (first audit T-AUD-938: 0 / 0 / 28).
- FIX: CSV-001 and CSV-005 (healthy engine, gas-only per R-OBD-PARTIAL, `expected_state` → `no_fault` per R-STATE,
  primary second source `cases_petrol.html:554`), CSV-081 and CSV-083 (invalid-sample sentinels, gas-only,
  `expected_top_fault` → SAMPLE_INVALID per T-AUD-797, `lab_decidability` → GASLab|OBD|DTC per `reconcile_master.py:92-101`;
  second sources `Vol7.md:9-10`, `cases_petrol.html:2151,2489`). Same pattern as the accepted EXT-220, case_028,
  LIB-P_100, CASE-046 and CASE-047 rows.
- DROP 24: R-IDLE gives no rpm anywhere in S01 (no document states rpm, ECT or an idle condition), so R-OBD-PARTIAL
  decides; 11 CSV-0xx faults are OBD/DTC-decided (tag **P**); CSV-052/095 have source gas sums > 18 (impossible for
  the named fault); CSV-022 and REAL-004 hit open T-AUD-835 pairs; REAL-001/002 have an unordered T-AUD-852 abort vs
  T-AUD-831 cranking; REAL-003 and MECH-005 are cold-start; REAL-005 is a loaded reading; MECH-001/004 contradict or
  exceed their card; MECH-002/003/006 have no document. No `wiki-dispute` line.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S01.md` (rewritten whole; commit e97fb0e0)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S01.csv` (header + 4 rows; commit e97fb0e0)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-957.md` (created; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-957.md` (this file; commit 2)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → only a parallel
  row's note untracked, `audit-T-AUD-fixes-20261211`, BASE `2c98d011`.
- Preconditions loop → `checked`, no `MISSING`.
- Verification steps 1-4 at base, after edit, and after commit 1 (exact block of the task).
- `gen_case_table.py C:/4DApp/recheck/T-AUD-957/draft.csv` for the FIX rows' `rulings`.
- `C:/4DApp/recheck/T-AUD-957/build.py` (throwaway, outside the clone) wrote the 4 CSV rows from the v6 rows.

## Validation evidence
- Step 1: base and after: 28 slice check lines, then `28`. (After commit 1 I re-ran it with the per-line echo
  suppressed; the count was `28` and the input file is read-only.)
- Step 2: base `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` (28 DROP); after: the same line,
  `csv bad 0`, exit 0.
- Step 3: after: `4`, `exit 0`. The previous decisive failure is absent: all four rows `O_REQUIRED=ABSENT (no OBD
  column)` (base: `O_REQUIRED=FAIL (missing: rpm)`); CSV-001/005 `C_NOFAULT=PASS`; CSV-081/083 fail only
  `G_VALIDITY` (sums 20.51, 21.5), the SAMPLE_INVALID they expect.
- Step 4: after commit 1, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-957.md` (committed in commit 2).
  Earlier runs also showed parallel row T-AUD-955 files (`progress_notes/T-AUD-955.md`, `.blocker.json`); left alone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above (28; 28/28 … csv bad 0; 4 + exit 0; nothing for this row's files after commit 2). |
| 2 | MET | `git show --stat e97fb0e0` → `S01.csv`, `S01.md` only; commit 2 → the note and this RESULT only. |

## Decisions the task did not specify
1. `diagnoseecu.md` (not in SPEC (f)) stays `own-wiki-derived`, as in the first audit.
2. CSV-005 NOx 15 is below the P_100 card's display band 20-80 (`cases_petrol.html:549`) but the card's decisive
   logic (`:554`) has no NOx term and 05:39 allows NOx ≤ 50 → FIX, not DROP. One line and one CSV row to flip if the
   reviewer reads the display band as binding.
3. CSV-081 `lambda_analyser` blanked: v6 0.9998 is not in the document, which gives a placeholder 0 (`diagnoseecu.md:528`).
4. CSV-083 O2 21.5 % kept: the expected answer is the rejection, and `cases_petrol.html:2489` blocks O2 > 20.5.
5. R-OBD-PARTIAL column set and FIX-row `rulings` follow the accepted S07/S09/S10/S11 rows (note, assumptions 2-3).

## Pre-existing changes preserved
Parallel row files (`progress_notes/T-AUD-954.md`, `T-AUD-955.md`, `T-AUD-955.blocker.json`) were not staged or
edited. All commits used pathspec.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> e97fb0e0` on the task branch (restores the first-audit S01 files).

## Remaining risks or uncertainties
- **Findings:** (1) A gas-only row has blank `ect`/`fuel_status` (T-AUD-841/811). `GAS_VOCABULARY.md:306-308` turns a
  `COLD_OPEN_LOOP_INVALID` input into SAMPLE_INVALID, while `:308` says the app sends only `STABILIZED_IDLE` or
  `CRANKING`. If the composition maps absent ECT to the cold bucket, the healthy gas-only rows (CSV-001/005 here, and
  EXT-220, case_028, LIB-P_100) expect `no_fault` where the engine gives SAMPLE_INVALID. That is a logic-row question,
  not a label change (SPEC (b)). (2) `diagnoseecu.md:528-529` stores 0 as a "no value" placeholder in Lambda_Gas and
  the OBD columns; v6 turned it into λ 0.9998 (CSV-081) and `obd_lambda` 0.0 (both rows). No `wiki-dispute`.
- Context use: ABSENT (no meter in this session).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-15T14:48:38Z | 2026-12-15T14:54:00Z | 5 | ABSENT |
| note + RESULT | 2026-12-15T14:54:00Z | 2026-12-15T14:55:01Z | 1 | ABSENT |

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2c98d011..HEAD   (before commit 2; commit 2 carries this file and the note)
81d03286 docs(T-AUD-955): RESULT branch and log lines
c9f23ef3 docs(T-AUD-955): S18 progress note, blocker record and RESULT
e97fb0e0 audit(T-AUD-957): S01 re-audit under SPEC (g): 0 VIABLE, 4 FIX (CSV-001/005 gas-only healthy, CSV-081/083 SAMPLE_INVALID), 24 DROP
2486d4d6 audit(T-AUD-955): S18 viability verdicts (0 VIABLE, 0 FIX, 26 DROP) and header-only CSV
0febe8e1 T-AUD-954 accepted: S17 0/0/27; B87 step-3 wording fixed in 958, 959, 961
eca35c2d docs(T-AUD-954): RESULT branch and log lines
98c7043e docs(T-AUD-954): S17 progress note, blocker record and RESULT
bac57f31 audit(T-AUD-954): S17 viability verdicts (0 VIABLE, 0 FIX, 27 DROP)
```
Only e97fb0e0 and the following docs commit are this row's; the others are parallel rows on the shared branch.
