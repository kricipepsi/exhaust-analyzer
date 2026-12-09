# Result

## Status
completed

## Summary
`misfire.json` R1: MF-002 longft1 `ge 8.0 -> ge 10.0` (CK0516), MF-002 shrtft1 `ge 5.0 -> ge 10.0` (CK0517), MF-003
longft1 `le -5.0 -> le -10.0` (CK0520). Source is S030 (+/-10 % problem onset). The NEW `test_t_aud_343_fix_values`
pins the three values. It failed on the base (`assert ('ge', 8.0) == ('ge', 10.0)`) and passes after the edit. The
register is re-keyed: CK0516/0517/0520 now carry the new literals and are CONFIRMED (row T-AUD-343). Facts are
rebuilt. The four claims checks and the facts check print OK. No v7 per-dimension count moved.

## Files changed
- `labs/comlab/registry/rules/misfire.json` (3 value lines)
- `labs/comlab/registry/tests/test_misfire_rules.py` (NEW test, +15 lines)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (3 rows each)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `FACTS.csv` (3 rows each); `FACT_MEMBERS.csv`, `retired.csv` unchanged
- `apps/wired/audit_tasks/progress_notes/T-AUD-343.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-343.md` (created)

## Commands executed
First action, Preconditions, base runs of Verification steps 1, 2, 3, 5 and 6, the red run of the NEW test, the R1
edit (`json`, byte-identical round trip asserted), `resync_register.py --register comlab-code --base 511f5128` (dry run,
then `--apply --drop-gone`), the csv edits (`csv` module, LF kept), `facts/facts.py build`, Verification steps 1-7,
`apps/ui` pytest, ruff, ruff `--select S`, pyright. Details are in the progress note.

## Validation evidence
| step | base (511f5128) | after |
|---|---|---|
| 1 comlab | 989 passed, 5 skipped | 990 passed, 5 skipped |
| 2 apps/wired | 200 passed | 200 passed |
| 3 fault_family / fault_code / state / confidence / perception_gap / demotion_note_contains | 95 / 175 / 8 / 134 / 75 / 5 | 95 / 175 / 8 / 134 / 75 / 5 |
| 5 claims | 4 x CLAIMS OK | 4 x CLAIMS OK (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 facts | CONFIRMED 101, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 284 | CONFIRMED 104, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 281 |
| apps/ui (report-only) | 138 passed (task baseline) | 138 passed |

Changed facts counts: CONFIRMED +3 (101 -> 104) and PARTLY -3 (284 -> 281), from the 3 rulings. No other count moved.

Step 4 (BASE_RUN 20261210_000440 -> 20261210_000834) printed these 37 cases, then `compared 314`. In all 37 cases,
fault_family and outcome are the same before and after:
era1_011 misfire FAIL; era1_015 misfire FAIL; era1_020 misfire PASS; era2_003 sensor_fault FAIL; era2_017 exhaust_leak
FAIL; era2_020 misfire PASS; era3_005 rich_mixture FAIL; era3_008 misfire FAIL; CASE-012 exhaust_leak FAIL; CASE-023
rich_mixture FAIL; CASE-024 misfire PASS; CASE-030 sensor_fault FAIL; CASE-036 exhaust_leak FAIL; CASE-037 rich_mixture
PASS; CSV-103 misfire PASS; CSV-116 cam_timing PASS; CSV-119 misfire PASS; CSV-120 misfire PASS; CSV-121 exhaust_leak
FAIL; CSV-122 exhaust_leak FAIL; CSV-125 rich_mixture FAIL; CSV-126 misfire FAIL; EXP-N010 rich_mixture FAIL; EXP-N014
sensor_fault FAIL; EXP-N017 misfire FAIL; EXT-205 exhaust_leak FAIL; EXT-207 catalyst_failure FAIL; EXT-208
catalyst_failure FAIL; EXT-209 cam_timing PASS; EXT-210 catalyst_failure FAIL; EXT-217 rich_mixture FAIL; EXT-222
misfire PASS; EXT-224 misfire PASS; MECH-002 misfire PASS; MECH-006 misfire PASS; case_005 misfire PASS; case_010
catalyst_failure FAIL.
A field-level diff shows `verdict.differential_siblings` changes in all 37 cases (MF-002/MF-003 leave or move in the
sibling list). era3_008 (category lean_condition) is the only case whose `fault_code` changes: MF-002 -> MF-001. Its
outcome and every dimension stay as they were (fault_code FAIL before and after). This is an honest delta; no case or
rule was refit.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | red run `assert ('ge', 8.0) == ('ge', 10.0)`; after, step 1 `990 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff 511f5128 -- labs/comlab/registry/rules/misfire.json`: only the 3 R1 value lines (R3 had nothing to change) |
| 3 | MET | Validation evidence above: 37 cases and the counts before and after |
| 4 | MET | step 5: 4 x CLAIMS OK; step 6: `OK facts`; CK0516/0517/0520 updated in claims, crosscheck and RULINGS |
| 5 | MET | step 7 after the docs commit: no output (see below) |

## Decisions the task did not specify
- R3: no MF-002/MF-003 description states a trim edge, so no description changed.
- R4: no row was deleted, so the test has no "row is gone" assertion. It asserts one row per (rule, pid) and the exact
  (operator, value). It follows the `test_t_aud_342_fix_values` form.
- crosscheck note: I appended ` T-AUD-343: now <new> (<source>).` with one space separator, in the form T-AUD-342 used.
  `<new>` is written as ASCII `>= 10.0 %` / `<= -10.0 %`, as T-AUD-342 did.
- RULINGS note `<old>` is written `>= 8.0`, `>= 5.0`, `<= -5.0`, and `<new>` names the pid, as in T-AUD-342's rows.
- I committed the note and RESULT as a third commit (`docs(T-AUD-343)`) so that step 7 prints nothing. This follows
  T-AUD-342's fc610660.
- P1 said 986 passed. My base run gave 989 (earlier rows added tests). Per the task, my base run is the baseline.

## Pre-existing changes preserved
The tree was clean at the start. The v7 `runs/` folders are git-ignored output of `run_suite.py` and do not show
in `git status`.

## Rollback
On `audit-T-AUD-343`: `git reset --hard 511f5128` (task branch only), or revert the three commits.

## Remaining risks or uncertainties
- era3_008 now wins with MF-001 in place of MF-002. Both are wrong for its expected lean_condition answer, so no count
  moved.
- The `ruff --select S` S101 count rose from 28 to 30 (asserts in the NEW test). This is the file's test idiom.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-343
$ git -C repo log --oneline 511f5128..HEAD (before the docs commit)
dd395b7d audit(T-AUD-343): re-key comlab register; CK0516/0517/0520 CONFIRMED at +/-10.0 %
7043fb5f fix(T-AUD-343): misfire MF-002/MF-003 fuel-trim edges at +/-10 % (S030); NEW test_t_aud_343_fix_values
plus the docs commit holding this file (docs(T-AUD-343): progress note and result).
```
