# Result

## Status
completed

## Summary
The viability audit of slice S10 (27 v6 cases, case_024 .. case_050) is done. The verdict counts are **0 VIABLE, 1 FIX,
26 DROP**. The one case document is `CE/additionalnewcases.md` (own-wiki-derived). The only case with a primary-cited
second source that agrees is case_028, a healthy engine. It is FIXed to a gas-only row (R-OBD-PARTIAL; R-STATE
`no_fault`, band 0.0-0.35) and supported by `cases_petrol.html:554`. The DROPs come from five causes, and a case
can have more than one:
- the document gives no live rpm or ECT, and the fault is decided by DTC, OBD or sensor values (R-OBD-PARTIAL);
- an impossible gas/λ set from the document (10 rows with a NOx-0 Brettschneider gap > 0.05, and case_044
  `G_LAMBDA=FAIL`);
- trims that the PID cannot encode (±127);
- cold start or cranking;
- an undecided expected fault ("X or Y", "if it exists").

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S10.md` (new; commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S10.csv` (new, header plus 1 row; commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-947.md` (new; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-947.md` (new; commit 2)

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`.
  BASE `682364ed`.
- Preconditions loop: `checked`.
- `check_case.py` on v6 (base and after), `check_slice.py 10` (base: `S10.md missing`).
- `lambda_chem`/`sample_validity` with NOx = 0 on the 21 NOx-blank rows (formula only; progress note, assumption 2).
- A Python keyword scan of the primary-cited sources for each case's DTC and fault.
- `gen_case_table.py slices/S10.csv` for the FIX row's `rulings`.
- `check_case.py slices/S10.csv`.
- Verification steps 1-4.

## Validation evidence
- Step 1: 27 check lines, then `27`.
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0` (exit 0). The base failure `S10.md missing` is gone.
- Step 3: `1`, `exit 0`. The case_028 row has `G_VALIDITY=PASS (VALID; 15.11)`, `G_LAMBDA=PASS (1.018 vs 1.000)`,
  `O_RANGE/O_REQUIRED=ABSENT (no OBD column)` and `C_NOFAULT=PASS`.
- Step 4: after commit 2, `git status --porcelain` shows no line for this row's files (recorded below).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above. |
| 2 | MET | `git show --stat 74ddd1bc` touches S10.md and S10.csv only. Commit 2 touches the note and this RESULT only. All four paths are in `### Files to touch ###`. |

## Decisions the task did not specify
- The document numbers cases as "Case NN", not `case_0NN`. I mapped them by number and v6 `description`.
- `G_LAMBDA` on NOx-blank rows: I applied the same formula with NOx = 0 and showed that NOx only raises `lambda_chem`.
  A gap > 0.05 is therefore a real failure.
- The v6 `rpm` 850 and `ect` 90 are not in the document. I applied R-OBD-PARTIAL to the document's values, not to the
  v6 cells, as in S07 EXT-220 and the T-AUD-943 EXT-201 change.
- For case_049, the "pending" P0171 cannot be carried by v6 `dtcs`. Under T-AUD-815 that makes `no_fault` undecided,
  so the verdict is DROP and not a FIX that blanks `dtcs`.
- For case_028, T-AUD-789 moves the no-fault confidence, so the R-STATE default band 0.0-0.35 replaces the v6 0.0-0.30.

## Pre-existing changes preserved
At First action, `?? apps/wired/audit_tasks/progress_notes/T-AUD-943.md` was present (parallel row T-AUD-943). I did not
touch it. That row then committed it (`98f17421`..`d6550cb5` lie between BASE and my commits on the shared branch).

## Rollback
`git -C C:/4DApp/repo revert <commit>` for each of this row's two commits, on `audit-T-AUD-fixes-20261211` (never
`main`).

## Remaining risks or uncertainties
- The NOx-0 λ argument relies on `lambda_chem` being monotonic in NOx. I checked this on two vectors at NOx 0, 500, 2000
  and 5000, not proved in general.
- The primary-source search was a keyword scan (DTC codes and fault words), not a full read of each source. A source
  that describes a case in other words could be missed. Each DROP also rests on at least one other cited cause.

## Findings
- No `wiki-dispute`: for case_036 the primary card (`cases_petrol.html:1169-1170`) and `gas_lab_ontology.yaml:255-262`
  agree, and the case disagrees with both.
- v6 data defects (for the v6 owner, not fixed here):
  - case_039 puts the upstream O2 voltage (0.45 V, document `:363`) in `o2_downstream_voltage`.
  - case_046 carries gas values that the document does not state (`:421`, "normal idle").
  - case_033 has family `ecu_fault` for an exhaust air leak.
  - 21 of 27 rows have blank `nox`.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 682364ed..HEAD   # before commit 2, which adds this file
74ddd1bc audit(T-AUD-947): S10 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and v7 rows
d6550cb5 T-AUD-943 accepted
e3126be7 docs(T-AUD-943): RESULT branch log
7296e3d7 audit(T-AUD-943): EXT-201 FIX to DROP per S07 precedent (no document ECT); S06 now 27 DROP
98f17421 audit(T-AUD-943): progress note and RESULT for S06 viability
```
