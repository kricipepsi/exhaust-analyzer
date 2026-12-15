# Result

## Status
completed

## Summary
Audited the 27 v6 cases of slice S07 (EXT-216 .. CASE-012) for viability under SPEC (b), (c) and (g). Verdict counts:
**0 VIABLE, 1 FIX, 26 DROP.** The FIX is EXT-220 (healthy baseline). It became a gas-only row under R-OBD-PARTIAL and
T-AUD-845, with the primary-cited P_100 card (`cases_petrol.html:554`) as the second source. Its state is `no_fault`
under R-STATE. `S07.csv` holds that one row. No engine was run.

The main drop reasons are:
- All 27 sources are own-wiki-derived (`additionalcases.cvs`, `additionalcases1.md`).
- No EXT document states a live rpm or a live ECT.
- Most faults are decided by trims, MAF, DTC, freeze-frame or cross-count evidence (R-OBD-PARTIAL tag P).
- Two cases diagnose a cold start.
- Three cases have impossible gas sets on the document's own values (EXT-224 and EXT-236 `G_LAMBDA=FAIL`, CASE-010
  `G_VALIDITY=FAIL`).
- The documents of CASE-011 and CASE-012 give no gas values.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S07.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S07.csv` (created, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-944.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-944.md` (created, commit 2)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current`, `git rev-parse --short HEAD` → `b3f11dfa`.
- Preconditions loop → `checked`.
- `check_case.py` on v6 (Verification 1), saved to `C:/4DApp/recheck/T-AUD-944/checks.txt`.
- Reads of `additionalcases.cvs:17-41`, `additionalcases1.md:16-27`, wiki `05:36-42`, `06a` (grep), `04:44-53`,
  `cases_petrol.html:550-556` and `:2382-2400`.
- `C:/4DApp/recheck/T-AUD-944/build_csv.py`, then `gen_case_table.py` on the draft row. Output: `EXT-220 | 841, 789, 811`.
- Verification steps 1-4, then the two commits.

## Validation evidence
- Step 1: 27 check lines, then `27` (base and after).
- Step 2: base `S07.md missing` (exit 1); after `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0` (exit 0).
- Step 3: after `1`, `exit 0`. The EXT-220 row: `G_VALIDITY=PASS (sum 15.5)`, `G_LAMBDA=PASS (1.006 vs 1.000)`,
  `O_REQUIRED=ABSENT (no OBD column)`, `C_NOFAULT=PASS`. The v6 `O_REQUIRED=FAIL (missing: rpm)` is gone.
- Step 4: after both commits, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-945.md` (parallel row, not touched).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states above. |
| 2 | MET | `git log --stat b3f11dfa..HEAD` touches only the four `### Files to touch ###` paths. |

## Decisions the task did not specify
- The `additionalcases.cvs` data rows have 26 fields against a 32-field header, with no `*_2500` fields. I read them by
  value order (every value then matches v6). Consequence: the v6 `*_2500` values of EXT-222/223 and the v6 `ect`=80
  are not in the document (note A1).
- R-IDLE was not applied. It supplies only `rpm`, and no EXT document states a live ECT (note A2).
- The gas-only FIX row also blanks `fuel_status` and the freeze-frame columns and sets `active_labs` `GAS`, as the
  accepted S11 LIB-P_100 row does (note A3).
- E10 counts as petrol (note A4). CASE-009 dropped for another reason: the oxygenate value conflicts, and there is no
  NOx in the document.
- EXT-231 (healthy, but its top fault is an O2 cross-count benchmark) is DROP P, not a gas-only FIX. Its expected top
  fault rests on evidence that no column carries.

## Findings
- v6 EXT-240 family `lean_condition` contradicts its own document label (`..._Rich_...`) and its gases (λ 0.96, CO 1.5).
- v6 `ect`=80 and `fuel_status=Closed_Loop` on the EXT rows, and the `*_2500` gases of EXT-222/223, are not in the
  source (the same pattern S01 found for `diagnoseecu.md`).
- EXT-223's worn-ring signature (HC high at idle, falling at 2500) is the opposite of wiki `06a:119,142`. The source is
  own-wiki-derived, so this is not an R-WIKI `wiki-dispute`.
- CASE-009: the description `Ocv=0.054` contradicts the source `O_cv=0.017` (`additionalcases1.md:16`).
- No `wiki-dispute` line in S07: no S07 source is primary-cited.

## Pre-existing changes preserved
- `apps/wired/audit_tasks/progress_notes/T-AUD-945.md` (untracked, parallel row) was left alone. Both commits used a
  pathspec.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for the two T-AUD-944 commits on `audit-T-AUD-fixes-20261211` (no push was made).

## Remaining risks or uncertainties
- EXT-220 triggers T-AUD-841: an absent ECT is a cold engine for the thermal gate. With every OBD column blank, the
  engine may treat the sample as cold or open-loop, not healthy. The expected `no_fault` follows the document
  (hot idle), as for the accepted S11 LIB-P_100 row. An engine disagreement is a logic-row finding.
- `S07.csv` has CRLF line ends in the working copy. Git stores LF.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b3f11dfa..HEAD
92e0bd6b docs(T-AUD-944): progress note and RESULT for S07 viability
1ef34c16 audit(T-AUD-944): S07 viability: 1 FIX (EXT-220 gas-only row), 26 DROP
```
A third commit (this branch-log paste) follows `92e0bd6b`. Finish clock: 2026-12-15T14:13:05Z. Final
`git status --porcelain` shows only parallel-row files (`progress_notes/T-AUD-945.md`, `slices/S08.csv`).
