# T-AUD-353 progress note

BASE_RUN: 20261210_010011

## Baseline (First action, 2026-12-09T23:59:34Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-353`. BASE = `80e7fd72`.
- P0: `OV-004 ect_c gt 105.0` (matches).
- Preconditions: `checked`, no MISSING.
- step 1 (comlab registry tests): `996 passed, 5 skipped in 9.48s` (P1 was 986; earlier rows of the night added tests).
- step 2 (apps/wired): `200 passed in 8.58s` (= P2).
- step 5: `CLAIMS OK group=comlab candidates 754 covered claims 808`, `group=gaslab 188/191`, `group=rest 406/447`, `group=vinlab 122/122`.
- step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 116, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 269`.
- v7 base run `20261210_010011` (rc 0): fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-353`, BASE `80e7fd72`, P0 line printed as expected.
- (b) Red: the NEW test's assertion, run on the base file as a one-liner, fails with
  `AssertionError: OV-004 ect_c: {'pid': 'ect_c', 'operator': 'gt', 'value': 105.0, ...}` (the intended reason: the old edge).
- (c) Independent value: `RULINGS.csv` row CK0606 says `> 110 °C for a DEFINITIVE call (S037 band edge)`, FIX; R1 says `gt 110.0`. They agree.
- (d) No contradiction. R3 is a no-op: OV-004's description holds no `105` (checked with a json dump of the rule). R2: no DTC rows change.
- (e) Teach-back: change OV-004 `ect_c gt 105.0` to `gt 110.0` in `overheating.json`, rename and repin `test_ov004_ect_definitive_105` to `_110`, add `test_t_aud_353_fix_values`, then re-key the register (CK0606 value, crosscheck, ruling CONFIRMED) and rebuild the facts. The decisive check: the NEW test goes red to green, steps 1/2 have no failures, step 5 prints four CLAIMS OK, and step 6 prints OK facts.

## Assumptions worked past
- R3: OV-004's description does not state 105, so the description is unchanged.
- The `json.dumps(indent=2, ensure_ascii=True)` round trip reproduces the base file byte for byte (checked: `True`).

## Work
- R1: OV-004 `ect_c gt 105.0` -> `gt 110.0` (json round trip; the diff against BASE is the one value line 127).
- R2: no DTC rows. R3: no-op (the description has no 105).
- R4: `test_ov004_ect_definitive_105` renamed `test_ov004_ect_definitive_110` and repinned to 110.0. NEW `test_t_aud_353_fix_values`.
  Red on the base rule file (the rule file stashed by git, with the new test file):
  `AssertionError: OV-004 ect_c: {'pid': 'ect_c', 'operator': 'gt', 'value': 105.0, ...}` -> `2 failed, 31 passed`
  (the NEW test and the repinned pin). Green after: comlab `997 passed, 5 skipped`.
- Commit 1 `5f3d3961`.
- R6 dry run `resync_register.py --register comlab-code --base 80e7fd72`: `CHANGED K3499 overheating.json:127->127 "value": 110.0`,
  `moved 0 changed 1 gone 0 claims re-keyed 1`. `git show 80e7fd72:...overheating.json | sed -n '127p'` = `"value": 105.0,`: the line I edited. No GONE line.
  Applied with `--apply --drop-gone`. CK0606: claims `> 110.0`; crosscheck code_value `> 110.0` and note appended; RULINGS CONFIRMED, row T-AUD-353.
  `facts.py build`: CONFIRMED 116 -> 117, PARTLY 269 -> 268 (F0325). No retirement, so `retired.csv` and `FACT_MEMBERS.csv` are unchanged.
- Commit 2 `31ea8408`.

## VERIFICATION GATE
- step 1: `997 passed, 5 skipped` (base 996 + the NEW test), no failed. case_library.html restored.
- step 2: `200 passed`, no failed.
- step 3: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5 (same as base).
- step 4: no moved case; `compared 314` (base `20261210_010011` vs `20261210_010345`).
- step 5: four `CLAIMS OK` lines (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- step 6: `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 117, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 268`.
- step 7: only this note before the docs commit. It is empty after the docs commit.
- report-only: apps/ui `138 passed` (= baseline).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff against BASE touches only overheating.json line 127, the test file (one rename and repin, plus the NEW test), and the R6 register files. CLEAN.
- `py_compile` OK; `ruff check` clean; `ruff --select S`: only S101 `assert` in pytest tests (41, same pattern as the existing tests); pyright `0 errors, 0 warnings`.
- The NEW test follows the sibling pattern (`test_t_aud_351_fix_values`). No mocked or weakened assertion. Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-09T23:59:34Z | 2026-12-10T00:04:25Z | 4.8 | ABSENT |
