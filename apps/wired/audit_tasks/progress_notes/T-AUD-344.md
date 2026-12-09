# T-AUD-344 progress note

BASE_RUN: 20261210_001234

BASE: 5f9598d5 (branch audit-T-AUD-344, `git status --porcelain` empty)

## Baseline (First action, 2026-12-09T23:11:58Z)
- P0 lines printed as pinned: `RM-001 longft1 le -10.0`, `RM-001 shrtft1 le -5.0`, `RM-002 longft1 le -8.0`, `RM-003 longft1 le -5.0`.
- Preconditions: `checked`, no `MISSING`.
- Step 1 (comlab registry tests): `990 passed, 5 skipped` (P1 said 986; earlier rows of the night added tests; this is the baseline).
- Step 2 (apps/wired): `200 passed` (= P2).
- Step 5: `CLAIMS OK` comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 104, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 281`.
- Base v7 run 20261210_001234: fault_family 95, fault_code 175, state 8, confidence 134, perception_gap 75, demotion_note_contains 5.
- `json.dumps(d, indent=2, ensure_ascii=True)` reproduces rich_mixture.json byte for byte: `True`.

## Readiness
- (a) Starting state matches the task: clean tree, branch audit-T-AUD-344, BASE 5f9598d5, P0 lines exact.
- (b) The NEW test must fail on the base at the RM-001 shrtft1 assertion (value -5.0, expected -10.0). Recorded below after the red run.
- (c) Independently derived: S030 problem onset is -10 % for every R1 row, so all three new values are `le -10.0`; RM-001 longft1 is already -10.0 and stays.
- (d) No contradiction. R3: no RM-001..003 description states a trim number (RM-001 says "negative fuel trims"), so R3 changes nothing. R1 deletes no row, so the test has no "row is gone" assertion.
- (e) Teach-back: set RM-001 shrtft1, RM-002 longft1 and RM-003 longft1 to `le -10.0` in rich_mixture.json and pin all four trim rows in a NEW test that is red on the base. Then re-key the register so CK0613/0615/0619 carry -10.0 and are CONFIRMED, and the claims and facts checks print OK.

## Assumptions worked past
- The NEW test follows the sibling `test_t_aud_342_fix_values` (lean_condition) pattern and also pins the unchanged RM-001 longft1 -10.0 row, as that sibling pins LC-001 longft1.

## Red run (R4)
`pytest registry/tests/test_rich_mixture_rules.py -k t_aud_344` on the base rule file:
`AssertionError: RM-001 shrtft1: {... 'operator': 'le', 'value': -5.0, ...}` / `assert ('le', -5.0) == ('le', -10.0)`.
This is the intended reason. After the edit, the file gives `17 passed`.

## R6 resync dry run (base 5f9598d5)
`CHANGED K3516 :28->28`, `CHANGED K3535 :80->80`, `CHANGED K3549 :119->119`; moved 0, changed 3, gone 0.
`git show 5f9598d5:labs/comlab/registry/rules/rich_mixture.json | sed -n '<n>p'` gives `"value": -5.0,` (28), `"value": -8.0,` (80), `"value": -5.0,` (119): each is a line I edited. There is no GONE line. Applied with `--apply --drop-gone`.

## VERIFICATION GATE
- Step 1: `991 passed, 5 skipped` (base 990 + the NEW test), no failed. case_library.html restored.
- Step 2: `200 passed`, no failed.
- Step 3: fault_family 95 -> 94, fault_code 175 -> 175, state 8 -> 8, confidence 134 -> 133, perception_gap 75 -> 75, demotion_note_contains 5 -> 5.
- Step 4 (BASE_RUN 20261210_001234 vs 20261210_001602): 5 cases, `compared 314`:
  - era3_005 (expects rich_mixture): RM-001 -> CF-001, fault_family PASS -> FAIL.
  - CASE-035 (expects ignition_fault): RM-001 -> IF-002, fault_family FAIL -> PASS.
  - CSV-125 (expects ecu_fault): RM-001 -> CF-001, confidence FAIL -> PASS (fault_family stays FAIL).
  - EXP-N006 (expects sensor_fault): RM-001 -> SF-001, fault_family FAIL -> PASS.
  - EXT-209: RM-001 left differential_siblings; no dimension changed.
  Honest delta on synthetic cases. No case or rule was refit (R5).
- Step 5: four `CLAIMS OK` lines (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: ... CONFIRMED 107, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 278` (base: CONFIRMED 104, PARTLY 281).
- Step 7: empty after the docs commit.
- Report-only: apps/ui `138 passed` (baseline 138).
- Test file: py_compile OK; `ruff check` passed; pyright 0 errors. `ruff --select S`: 23 S101 (`assert` in a pytest file); 21 of them were there before; the 2 new ones follow the same pytest idiom.

## CODE REVIEW
- Scope: the rich_mixture.json diff against BASE is 3 lines (the R1 values). R2 and R3 change nothing (no DTC row changes, and no description states a trim number). The test file gets only the NEW test appended. The register diffs are 3 lines per file (candidates, claims, crosscheck, RULINGS, FACTS). FACT_MEMBERS.csv and retired.csv are unchanged (nothing retired).
- Contracts: no new field or key.
- Provenance: each pinned value carries its claim id; the S030 source is in the commit, the crosscheck note and RULINGS.
- Tests: no network; the test reads the JSON file only.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement and verify | 2026-12-09T23:11:58Z | 2026-12-09T23:16:41Z | 4.7 | ABSENT |
