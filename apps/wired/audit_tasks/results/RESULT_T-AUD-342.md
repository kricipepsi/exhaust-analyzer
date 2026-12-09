# Result

## Status
completed

## Summary
`labs/comlab/registry/rules/lean_condition.json` now holds the R1 values. LC-001 shrtft1 changed from `ge 5.0` to
`ge 10.0` (CK0442). LC-002 longft1 changed from `ge 3.0` to `ge 10.0` (CK0444). LC-003 longft1 changed from `ge 8.0` to
`ge 10.0` (CK0448). The NEW `test_t_aud_342_fix_values` failed on the base for the intended reason and passes after the
edit. I measured the v7 delta case by case: fault_family 91 -> 95, fault_code 172 -> 175, state 7 -> 8. I re-keyed the
comlab register (3 CHANGED, 0 GONE) and set the three rulings to CONFIRMED. Steps 5 and 6 print OK.

Branch: `audit-T-AUD-342` (`git -C repo branch --show-current`).
`git -C repo log --oneline dea455e6..HEAD`:
```
<docs commit>  docs(T-AUD-342): progress note and result
f28ecd2e audit(T-AUD-342): re-key comlab register; CK0442/0444/0448 CONFIRMED at >= 10.0 %
f457d1e1 fix(T-AUD-342): lean_condition positive-trim edges at S030 +10 % onset (CK0442/0444/0448)
```
(The sha of the docs commit cannot appear inside the file it commits. Run the log command to see it.)

## Files changed
- `labs/comlab/registry/rules/lean_condition.json`: three `value` fields (lines 28, 82, 131).
- `labs/comlab/registry/tests/test_lean_condition_rules.py`: NEW `test_t_aud_342_fix_values`.
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`: K2920/K2941/K2957 re-keyed by `resync_register.py`.
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv`: CK0442/0444/0448 value `≥ 10.0`.
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`: code_value `≥ 10.0`, plus the `T-AUD-342: now ...` note.
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: the three rows set to CONFIRMED, row T-AUD-342.
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rebuilt by `facts.py build` (3 lines).
- `apps/wired/audit_tasks/progress_notes/T-AUD-342.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-342.md` (created).
- Not changed: `retired.csv` (nothing retired) and `FACT_MEMBERS.csv` (the build left it the same).

## Commands executed
The First action, the Preconditions, and the baseline runs of steps 1, 2, 5 and 6. The v7 base run (`BASE_RUN:
20261209_235638`). A red run of the test file. The R1 edit through `json`. Commit 1. A v7 run after the edit
(`20261209_235758`). `resync_register.py --register comlab-code --base dea455e6`, first as a dry run, then with
`--apply --drop-gone`. The CSV edits through `csv`. `facts.py build`. Commit 2. The full `### Verification ###`
block (v7 run `20261209_235947`). The apps/ui tests. ruff on the test file. The progress note lists the exact
outputs.

## Validation evidence
- Step 1: `989 passed, 5 skipped` (the base was 988 passed, 5 skipped; +1 is the NEW test). No failed.
- Step 2: `200 passed` (= base and P2). No failed.
- Step 3, per-dimension counts, before -> after: fault_family 91 -> 95, fault_code 172 -> 175, state 7 -> 8,
  confidence 134 -> 134, perception_gap 75 -> 75, demotion_note_contains 5 -> 5.
- Step 4 printed 32 case lines, then `compared 314`:
  - 7 cases change their top verdict from LC-001 (lean_condition):
    - era2_017 -> EL-001 (exhaust_leak). Outcome FAIL -> FAIL. The fault_family dimension goes PASS -> FAIL.
    - CASE-012 -> EL-001. Outcome **PASS -> FAIL** (fault_family and fault_code).
    - CASE-036 -> EL-001. Outcome **PASS -> FAIL** (fault_family and fault_code).
    - EXT-205 -> EL-001. Outcome **PASS -> FAIL** (fault_family and fault_code).
    - CSV-121 -> EL-001. FAIL -> FAIL. No dimension changes.
    - CSV-122 -> EL-001. FAIL -> FAIL. No dimension changes.
    - EXT-233 -> NF-001 (no_fault). FAIL -> FAIL. The state dimension goes PASS -> FAIL.
  - 25 cases change only `differential_siblings`; family and outcome stay the same: era1_002, era1_004, era1_011,
    era1_015, era2_003, era3_008, CASE-013, CASE-021, CASE-030, CASE-033, CSV-101, CSV-116, CSV-119, CSV-120,
    EXP-N014, EXT-208, EXT-213, EXT-222, EXT-224, EXT-235, MECH-002, MECH-006, case_005, case_010, case_034.
  - These reconcile the count deltas: fault_family +4, fault_code +3, state +1. Per R5 this is an honest delta on
    synthetic cases. I refit no case and no rule.
- Step 5: four `CLAIMS OK` lines (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122), the same as the base.
- Step 6: `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 101, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193,
  PARTLY 284`. Changed counts against the base: **CONFIRMED 98 -> 101, PARTLY 287 -> 284**. The other counts did not
  change.
- Step 7: before the docs commit, only the untracked note showed. After it, the command prints nothing (I ran it after
  the commit; the result is in the final chat report).
- Report-only apps/ui: `138 passed` (= baseline 138).
- Absence of the earlier failure: the red line `assert ('ge', 5.0) == ('ge', 10.0)` is gone; the test file reports
  `15 passed`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Red on the base: `1 failed, 14 passed`, `assert ('ge', 5.0) == ('ge', 10.0)`. Green after. Step 1: 989 passed, 5 skipped. Step 2: 200 passed. |
| 2 | MET | `git diff dea455e6 -- labs/comlab/registry/rules/lean_condition.json` shows only the hunks `-28 +28`, `-82 +82` and `-131 +131`, each `value` changing to `10.0`. |
| 3 | MET | Validation evidence: all 32 step 4 cases, and the counts before and after. |
| 4 | MET | Step 5: four `CLAIMS OK`. Step 6: `OK facts`. CK0442/0444/0448 updated per R6; none retired. |
| 5 | MET | After the docs commit, `git status --porcelain` prints nothing. All 3 commits are on `audit-T-AUD-342`. |

## Decisions the task did not specify
- R3 changed nothing. No description of LC-001/002/003 states a trim edge (`grep -n -E '[0-9] ?%|percent|\+[0-9]'`
  on the file prints nothing).
- R4 says "each deleted row is gone", but R1 deletes no row, so the test has no deletion assertion. The test also
  pins the unchanged LC-001 longft1 `ge 10.0` (P0), and it checks that each pinned pid occurs exactly once in its
  rule.
- `crosscheck_comlab.csv`: I left the `verdict` column (MISMATCH for CK0442, CODE_ONLY for the others) and the old
  note text as they were, and only appended the note, because R6 names only code_value and the note. This follows
  the T-AUD-339 precedent (CK0310).
- The RULINGS note gives the attacked value in the form `>= 5.0` and the new value as `<pid> >= 10.0 %`, as the
  CK0310 row does.
- I committed the progress note and this RESULT as a third commit (`docs(T-AUD-342)`), so that step 7 prints nothing.
  Rows T-AUD-334/340/341 tracked their results the same way.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` was empty). Step 1 rewrote `case_library.html`, and I
restored it each time. The `v7/runs/*` folders are git-ignored and are not in the status.

## Rollback
On `audit-T-AUD-342`: `git revert` the docs commit, then `f28ecd2e`, then `f457d1e1`. Or reset the branch to `dea455e6`
(the branch only; `main` is not touched).

## Remaining risks or uncertainties
- Three synthetic cases (CASE-012, CASE-036, EXT-205) that LC-001 used to win now go to EL-001. Before this change
  they passed only through a shrtft1 edge below +10 %. The corpus or EL-001's evidence may need a separate row; I
  made no change for that.
- The CK0442 crosscheck verdict still reads MISMATCH, but the code (`>= 10.0`) now agrees with OW0239 (`> +10`). A
  later crosscheck pass may want to reclassify it. That is outside R6.
- Context use: ABSENT (no meter is available in this session).
