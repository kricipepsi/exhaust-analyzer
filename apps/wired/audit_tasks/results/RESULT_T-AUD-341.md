# Result

## Status
completed

## Summary
EF-003 (`ecu_fault.json`) longft1 and shrtft1 `in_range` bands go from -5.0..5.0 to -1.0..1.0 (a trim frozen at the ECU
default 0 %; S030 healthy LTFT 5-8 %, S037 OEM healthy STFT -5..+5 %). The NEW test `test_t_aud_341_fix_values` pins
both rows; it failed on the base (`assert [('in_range', -5.0, 5.0)] == [('in_range', -1.0, 1.0)]`) and passes now.
The register is re-keyed from BASE 3a2623b1 (changed 4, gone 0); CK0389-CK0392 carry the new value and are CONFIRMED.
Facts: CONFIRMED 94 -> 98, PARTLY 291 -> 287. The v7 corpus counts do not change; 17 cases lose EF-003 as a
differential sibling, and no winner or outcome moves.

## Files changed
- `labs/comlab/registry/rules/ecu_fault.json` (4 value lines, 145/146/154/155)
- `labs/comlab/registry/tests/test_ecu_fault_rules.py` (NEW `test_t_aud_341_fix_values`, appended)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (4 rows each)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (4 rows), `FACTS.csv` (F0166-F0169)
- `apps/wired/audit_tasks/progress_notes/T-AUD-341.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-341.md` (new)
- Not changed: `retired.csv`, `FACT_MEMBERS.csv` (no claim retired; facts build left them identical).

## Commands executed
- First action and Preconditions as written (BASE `3a2623b1`, P0 lines, `checked`).
- Base runs of Verification steps 1, 2, 5, 6 and `v7/run_suite.py` (BASE_RUN `20261209_234831`).
- NEW test on the base rule file (red), R1 edit with `json.dumps(d, indent=2, ensure_ascii=True)`, the test again (green).
- `resync_register.py --register comlab-code --base 3a2623b1` (dry run), then with `--apply --drop-gone`.
- `csv`-module edit of claims, crosscheck and RULINGS rows; `facts/facts.py build`.
- Verification steps 1-7; report-only `apps/ui` pytest; ruff, ruff `--select S`, pyright on the test file.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab `registry tests` | 987 passed, 5 skipped | 988 passed, 5 skipped (no failure) |
| 2 `apps/wired` | 200 passed | 200 passed (no failure) |
| 3 v7 counts | ff 91, fc 172, state 7, conf 134, pgap 75, demotion 5 | identical |
| 4 moved cases | - | 17 lines, then `compared 314` |
| 5 claims | 4x CLAIMS OK | 4x CLAIMS OK (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 facts | CONFIRMED 94, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 291 | CONFIRMED 98, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 287 |
| 7 status | clean | clean (pasted below) |
| apps/ui (report-only) | 138 baseline | 138 passed |

Previous decisive failure absent: the NEW test's base failure (`-5.0, 5.0` != `-1.0, 1.0`) no longer occurs.

Step 4 cases (each: only `verdict.differential_siblings` changed, EF-003 removed; family and outcome unchanged):
era2_006 catalyst_failure FAIL, CSV-113 misfire FAIL, CSV-114 misfire FAIL, CSV-117 sensor_fault FAIL, CSV-118 misfire
PASS, EXP-N006 rich_mixture FAIL, EXP-N023 sensor_fault FAIL, EXP-N026 ignition_fault FAIL, EXT-211 lean_condition
FAIL, EXT-212 lean_condition FAIL, EXT-223 misfire PASS, MECH-001 sensor_fault FAIL, MECH-004 misfire FAIL, MECH-005
sensor_fault FAIL, case_004 ecu_fault FAIL, case_027 ecu_fault PASS (winner EF-004), case_044 sensor_fault FAIL.

Changed facts counts: CONFIRMED +4 (94 -> 98), PARTLY -4 (291 -> 287); facts F0166-F0169.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red on base (note § Red gate), green after; step 1 `988 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff 3a2623b1 -- labs/comlab/registry/rules/ecu_fault.json`: only lines 145, 146, 154, 155 |
| 3 | MET | per-dimension counts before and after, and all 17 step-4 cases, listed above |
| 4 | MET | step 5 four `CLAIMS OK`; step 6 `OK facts`; CK0389-CK0392 updated and CONFIRMED (none retired) |
| 5 | MET | step 7 prints nothing after the docs commits (below) |

## Decisions the task did not specify
- R3: no description edit; EF-003's description says "frozen at or near zero" and does not state the ±5 % band.
- R4 "each deleted row is gone": R1 deletes no row, so the test asserts only the two new bands.
- Register `<source>` text: `S030` for CK0389/CK0390 and `S037` for CK0391/CK0392, the short form T-AUD-340 used.
- The crosscheck note suffix is appended with one space, as T-AUD-340 did.
- The note and this RESULT are committed on the task branch (step 7 must print nothing), as T-AUD-340 did.

## Pre-existing changes preserved
None existed: the tree was clean at the First action.

## Rollback
On `audit-T-AUD-341`: `git revert 8e36605c 3ce8bbcd` (register, then rules and test), or Cowork drops the branch.

## Remaining risks or uncertainties
- P1 named 986 passed; the base had 987 (an earlier row added a test). My base run is the baseline.
- `ruff --select S` reports 37 S101 on the test file (pytest asserts, the existing pattern of the file).
- Step 4's one-liner prints a case with an unchanged family and outcome when only the sibling list moves; all 17 are of that kind.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-341
$ git -C repo log --oneline 3a2623b1..HEAD   (before this branch-and-log commit)
3f2c5edb docs(T-AUD-341): progress note and result
8e36605c audit(T-AUD-341): re-key register from 3a2623b1 (changed 4, gone 0); CK0389-CK0392 now -1.0/1.0, CONFIRMED; facts rebuilt (CONFIRMED 94->98, PARTLY 291->287)
3ce8bbcd fix(T-AUD-341): EF-003 frozen-trim band longft1/shrtft1 -5.0..5.0 -> -1.0..1.0 (CK0389-CK0392; S030, S037); NEW test_t_aud_341_fix_values
$ git status --porcelain   (step 7)
(nothing)
```
One further commit, `docs(T-AUD-341): result branch and log`, adds this section.
