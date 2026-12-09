# T-AUD-343 progress note

BASE_RUN: 20261210_000440

## Baseline (First action, 2026-12-09T23:04Z)
- `git status --porcelain`: empty; branch `audit-T-AUD-343`; `BASE` = `511f5128` (ledger: T-AUD-342 accepted).
- P0 lines: `MF-002 longft1 ge 8.0`, `MF-002 shrtft1 ge 5.0`, `MF-003 longft1 le -5.0` (match).
- Preconditions: `checked`, no MISSING.
- step 1 base: `989 passed, 5 skipped` (P1 said 986; earlier rows of the night added 3 tests; this is the baseline).
- step 2 base: `200 passed` (= P2).
- step 3 base (BASE_RUN 20261210_000440): fault_family 95, fault_code 175, state 8, confidence 134, perception_gap 75,
  demotion_note_contains 5.
- step 5 base: CLAIMS OK comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- step 6 base: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 101,
  CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 284`.

## Readiness
- (a) Starting state matches: clean tree, branch audit-T-AUD-343, BASE 511f5128, P0 lines exact.
- (b) The NEW test `test_t_aud_343_fix_values` must fail on the base on the MF-002 longft1 row (`('ge', 8.0) != ('ge', 10.0)`); the failing line is recorded below after the red run.
- (c) Independently derived: S030 problem onset is +/-10 % trim, so the edges become ge 10.0, ge 10.0, le -10.0; the test asserts exactly (operator, value) == ('ge', 10.0), ('ge', 10.0), ('le', -10.0), one row each.
- (d) No contradiction: R1 changes three values; R2 no DTC rows; R3 is vacuous (no MF-002/MF-003 description states a trim edge: `grep -n description misfire.json`, lines 76 and 150 hold no number); no row is deleted, so the "deleted row is gone" clause has no population.
- (e) Teach-back: misfire.json MF-002 longft1/shrtft1 move to >= 10.0 % and MF-003 longft1 to <= -10.0 %, pinned by a NEW test, and the register is re-keyed so CK0516/0517/0520 read the new literals and are CONFIRMED. The decisive checks are the NEW test going red->green and steps 5/6 printing four CLAIMS OK and OK facts.

## Assumptions worked past
- P1 differs from the base run (989 vs 986 passed); per the task, my base run is the baseline.
- R3 has no population: no MF-002/MF-003 description states a trim edge, so no description changes.
- No description edit (R3 vacuous); no row deleted, so the test asserts only the three R1 values (one row each).
- Step 7 shows this note while it is untracked. To make step 7 print nothing (criterion 5), the note and RESULT go in
  a third commit `docs(T-AUD-343)`, the same way T-AUD-342 did (fc610660). Deliverable 3 names both files.

## Red run (base, after adding the test, before the rule edit)
`pytest registry/tests/test_misfire_rules.py -k t_aud_343` failed:
`AssertionError: MF-002 longft1: {... 'operator': 'ge', 'value': 8.0 ...}` / `assert ('ge', 8.0) == ('ge', 10.0)`.
This is the intended reason.

## Work
- R1: edited with `json` (round trip byte-identical, asserted before writing); 3 values changed; `git diff` is 3 lines.
- Commit 1 `7043fb5f` (rule + test). Step 1 then: `990 passed, 5 skipped`; step 2: `200 passed`.
- R6 dry run from BASE 511f5128: `CHANGED K3165 :88`, `CHANGED K3168 :96`, `CHANGED K3191 :162`; `moved 0 changed 3 gone 0`.
  Base lines 88/96/162 are `"value": 8.0,`, `"value": 5.0,`, `"value": -5.0,`: each is a line I edited. No GONE line.
- `--apply --drop-gone`: candidates_comlab.csv only (3 hashes/texts). claims, crosscheck, RULINGS edited with `csv`
  (LF kept; diff 3 rows each). facts build: FACTS.csv 3 rows; FACT_MEMBERS.csv and retired.csv unchanged.
- Commit 2 `dd395b7d` (register).

## Corpus delta (BASE_RUN 20261210_000440 -> 20261210_000834)
Per-dimension counts are unchanged: fault_family 95, fault_code 175, state 8, confidence 134, perception_gap 75,
demotion_note_contains 5. Step 4 prints 37 cases, with `compared 314`. In each case, fault_family and outcome are the
same before and after. The field that moves is `verdict.differential_siblings` (37 cases). Only era3_008 (category
lean_condition, FAIL -> FAIL, all dimensions the same) also changes `fault_code` MF-002 -> MF-001. MF-002 no longer
wins there because its trims are below the new +10 % edge.

## VERIFICATION GATE
- step 1: `990 passed, 5 skipped` (base 989 + NEW test), no failed. PASS
- step 2: `200 passed`, no failed. PASS
- step 3: counts block printed (as above). PASS
- step 4: 37 lines, `compared 314`. PASS
- step 5: four `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122). PASS
- step 6: `OK facts: ... CONFIRMED 104, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 281`. PASS
- step 7: only this note before the docs commit; after it, empty (re-run recorded in the RESULT).
- report-only apps/ui: `138 passed` (= baseline).

## CODE REVIEW
- Diff `git diff 511f5128 -- labs/comlab/registry/rules/misfire.json`: 3 value lines only. Clean.
- NEW test: py_compile OK; `ruff check` All checks passed; `ruff --select S`: 30 findings, all S101 (`assert`); the base
  file has 28. The 2 new ones are asserts in the test, the same idiom as the rest of the file. pyright: 0 errors.
- Register: each changed row traces to CK0516/0517/0520 or K3165/3168/3191. Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-09T23:04:04Z | 2026-12-09T23:10:09Z | 6 | ABSENT |
