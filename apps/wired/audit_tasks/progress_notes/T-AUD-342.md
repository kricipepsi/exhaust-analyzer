# T-AUD-342 progress note

BASE_RUN: 20261209_235638

## Baseline (First action, 2026-12-09T22:55:58Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-342`. BASE = `dea455e6`.
- P0 lines: `LC-001 longft1 ge 10.0`, `LC-001 shrtft1 ge 5.0`, `LC-002 longft1 ge 3.0`, `LC-003 longft1 ge 8.0` (= P0).
- Preconditions: `checked`, no MISSING.
- Step 1 (comlab registry tests): `988 passed, 5 skipped in 9.57s` (P1 was 986; an earlier row added 2 tests).
- Step 2 (apps/wired): `200 passed in 8.41s` (= P2).
- Step 5: CLAIMS OK comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 98, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 287`.
- v7 base run `20261209_235638`: fault_family 91, fault_code 172, state 7, confidence 134, perception_gap 75,
  demotion_note_contains 5.

## Readiness
- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-342`, P0 lines printed exactly; the file
  round-trips byte for byte through `json.dumps(d, indent=2, ensure_ascii=True)` (checked: `True`, no CR).
- (b) The NEW test `test_t_aud_342_fix_values` must fail on the base on the first R1 assertion (LC-001 shrtft1 is
  5.0, not 10.0); the red run is recorded below.
- (c) Independent expected values from R1: LC-001 shrtft1 ge 10.0, LC-002 longft1 ge 10.0, LC-003 longft1 ge 10.0;
  LC-001 longft1 stays ge 10.0. The test asserts exactly these.
- (d) No contradiction. R3 is a no-op: no description of LC-001/002/003 states a trim edge
  (`grep -n -E '[0-9] ?%|percent|\+[0-9]' lean_condition.json` prints nothing). R1 deletes no row, so the
  "each deleted row is gone" part of R4 has an empty population.
- (e) Teach-back: raise the three positive-trim edges in `lean_condition.json` to `ge 10.0` and pin them with one new
  test, then re-key the comlab register so CK0442/0444/0448 hold the new values and their rulings flip to CONFIRMED.
  The decisive checks are the new test red-then-green and steps 5/6 printing four `CLAIMS OK` and `OK facts`.

## Assumptions worked past
- Step 1 baseline is 988 passed, not P1's 986: the task says an earlier row may add tests, so my base run is the
  baseline.
- R3 changes no text (see (d)).

## Red run (R4, on the base rule file)
`registry/tests/test_lean_condition_rules.py`: `1 failed, 14 passed`. Failing line:
`AssertionError: LC-001 shrtft1: {... 'value': 5.0 ...}` / `assert ('ge', 5.0) == ('ge', 10.0)`: the intended reason.
After the R1 edit: `15 passed`.

## Work
- R1: three `value` fields changed with `json` (`git diff --stat`: 3 lines in, 3 out at lines 28, 82, 131). R2, R3: no change.
- Commit 1 `f457d1e1` (rule + test).
- v7 after run `20261209_235758` (and Verification run `20261209_235947`, identical step 4 listing, md5 2623f9c3...):
  fault_family 91 -> 95, fault_code 172 -> 175, state 7 -> 8, others unchanged. 32 cases differ: 25 only in
  `differential_siblings` (an LC sibling drops out); 7 change the top verdict from LC-001: era2_017, CASE-012,
  CASE-036, CSV-121, CSV-122, EXT-205 -> EL-001 (exhaust_leak), EXT-233 -> NF-001 (no_fault). PASS -> FAIL:
  CASE-012, CASE-036, EXT-205 (fault_family and fault_code); era2_017 fault_family dim PASS -> FAIL (outcome was
  already FAIL); EXT-233 state dim PASS -> FAIL. This reconciles the count deltas (+4, +3, +1). Honest delta per R5;
  no case or rule refit.
- R6 dry run: `moved 0 changed 3 gone 0 claims re-keyed 3`. CHANGED K2920 :28, K2941 :82, K2957 :131; base lines
  (`git show dea455e6:... | sed -n 'Np'`) are `"value": 5.0,`, `3.0`, `8.0`: each is a line I edited. No GONE line.
  Applied with `--apply --drop-gone`. claims/crosscheck/RULINGS edited with `csv` (round-trip checked, LF kept).
  Facts build: CONFIRMED 98 -> 101, PARTLY 287 -> 284; others unchanged.
- Commit 2 `f28ecd2e` (register + facts). `FACT_MEMBERS.csv` and `retired.csv` did not change.

## VERIFICATION GATE
- Step 1: `989 passed, 5 skipped` (base 988 + NEW test), no failed. case_library.html restored.
- Step 2: `200 passed`, no failed.
- Step 3: fault_family 95, fault_code 175, state 8, confidence 134, perception_gap 75, demotion_note_contains 5.
- Step 4: the 32 lines above, then `compared 314`.
- Step 5: four `CLAIMS OK` lines (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 101, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 284`.
- Step 7: before the docs commit only this note was untracked; after it, nothing (see RESULT).
- Report-only apps/ui: `138 passed` (= baseline).
Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff `dea455e6..HEAD` touches only the files in `### Files to touch ###`. The rule diff is the three R1 values.
- Test: the NEW test reads the file and checks operator and value for all four LC trim rows (including the unchanged
  LC-001 longft1), and that each one is unique. R1 deletes no row, so there is no "row is gone" assertion.
- ruff: `All checks passed!`. `ruff --select S`: S101 only (pytest `assert`, 19 pre-existing in the file, 2 new).
- Provenance: the S030 source is in the test docstring and in the register notes. The JSON has no comment field.
- No finding.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-09T22:55:58Z | 2026-12-09T23:00:39Z | 4.7 | ABSENT |
| finish (note, result) | 2026-12-09T23:00:39Z | 2026-12-09T23:01:44Z | 1.1 | ABSENT |

Total: 5.8 min (2026-12-09T22:55:58Z to 2026-12-09T23:01:44Z), under the 30 min estimate and the 50 min stop rule.
