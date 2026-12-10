# T-AUD-394 progress note — MAF per-litre gates at warm idle

BASE_RUN: 20261210_171528

## Baseline (First action, 2026-12-10T16:14:47Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-394`. BASE = `10919c80`.
- `lean_condition LC-003 maf lt 3.5 SUGGESTIVE`; `sensor_fault SF-004 maf ge 3.5 SUGGESTIVE`.
- `integration_shim.py:480: def _maf_per_litre(maf_gps, displacement_l)` (two parameters).
- Preconditions: `checked`, no MISSING.
- Step 1 base: `1044 passed, 5 skipped`. Step 2 base: `209 passed`.
- Step 5 base: four `CLAIMS OK` (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6 base: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 130, DESIGN_PARAMETER 508, OPEN 1132, PARTLY 317`.
- v7 base run `20261210_171528`: fault_family 84, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5. era2_017 base verdict: FAIL LC-003 lean_condition.

## Readiness
(a) Starting state matches the task: clean tree, branch `audit-T-AUD-394`, both rule rows and the two-parameter signature as P0 states.
(b) The NEW test must fail on the base: `_maf_per_litre` takes 2 arguments (TypeError on the 4-argument calls) and the rules still read `maf`; observed line recorded below under `## Red gate`.
(c) Independent derivation: 3.0 g/s / 2.0 L = 1.5 at rpm 800 <= 1100 and ECT 90 >= 70; era2_017 has `obd_engine_rpm` 2500 (> 1100), so its MAF leg abstains, LC-003 loses its only weak row, and fault_family failures go 84 -> 85, as P2/P3 state.
(d) No contradiction or missing decision: R1-R8 decide every edit; the rpm/ect_c pids exist in `_PID_DISPATCH` (`integration_shim.py:355-356`, freeze-frame `engine_rpm`, `coolant_temp_c`).
(e) Teach-back: the MAF legs of LC-003 and SF-004 now read `maf_per_litre`, which is None off warm idle (rpm > 1100 or ECT < 70) or with no displacement, and fire below 0.30 or above 3.5 g/s/L. The decisive check is the v7 diff: exactly `era2_017 LC-003 -> VL-001`, `changed 82 compared 314`, with fault_family 85.

## Assumptions worked past
- Context says era2_017's freeze frame is at 2800 rpm; the case CSV column `obd_engine_rpm` reads 2500. Both are > 1100, so the outcome is the same. Not decisive.
- HEAD is `10919c80`, not the ruling commit 6359fdd5; the task names the First action sha as BASE, so BASE = `10919c80`.

## Red gate
- NEW test on base: `9 failed` (7 TypeError/None on the 2-argument signature and the ungated observation `assert 1.5 is None`; 2 rule rows `[('maf', 'lt', 3.5)]`, `[('maf', 'ge', 3.5)]`).
- CK0646's crosscheck row and CK0447's keep `quantity` `maf`; R8 names only value, unit and condition, so the quantity stays.
- CK0643 crosscheck `verdict` stays `MATCH` against TW0238 (`≈ 1`); the wiki text is out of scope (Cowork's separate docs row). `check_code_claims.py` still prints `CLAIMS OK`.
- The note and the RESULT go in a third commit, so that step 7 prints nothing.

## Edits (R1-R6, commit fc10efa8)
- R1 `_maf_per_litre(maf_gps, displacement_l, rpm, ect_c)`: None on any None input, litres <= 0, rpm > 1100.0, ect_c < 70.0; docstring names T-AUD-394 and P1.
- R2 `_resolve_derived` passes `_resolve_pid_from_payload(payload, "rpm")` and `(payload, "ect_c")`.
- R3 LC-003 `maf_per_litre lt 0.30 g/s per litre`; SF-004 `maf_per_litre gt 3.5 g/s per litre`; SF-004 description re-worded.
- R4 NEW `test_t_aud_394_maf_warm_idle.py` (9 tests). R5/R6 re-keyed tests.

## VERIFICATION GATE
- step 1: `1053 passed, 5 skipped` (base 1044 + 9 new), no failed; case_library.html restored.
- step 2: `209 passed`, no failed.
- step 3: fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5 (= P3; base fault_family 84).
- step 4: `era2_017 LC-003 -> VL-001` then `changed 82 compared 314` (= P2; new run 20261210_171754).
- step 5: CLAIMS OK comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122.
- step 6: `OK facts: 2087 facts, 3803 claims; ... CONFIRMED 132, DESIGN_PARAMETER 508, OPEN 1132, PARTLY 315` (base CONFIRMED 130, PARTLY 317).
- step 7: empty after commit 3 (pasted in the RESULT).
- report-only: apps/ui `138 passed` (baseline 138). Import sanity `from wired import diagnose`: ok.
- R8 dry run: `moved 54 changed 2 gone 0`; CHANGED K2954 lean_condition.json:123 (base `"value": 3.5,`) and K3646 sensor_fault.json:159 (base SF-004 description): both are my R3 lines.

## CODE REVIEW
- py_compile/ruff: `All checks passed!` on the 5 touched .py files. ruff S: 73 findings, all S101 `assert` in test files (pytest idiom); 0 in `integration_shim.py`.
- pyright (1.1.410, venv interpreter) on shim and both MAF test files: `0 errors, 0 warnings`.
- Diff re-read: `git diff 10919c80 -- labs/comlab/registry/rules/` shows only the R3 lines (pid, operator, value, units, one description).
- Anti-orphan: the new `rpm`/`ect_c` arguments are read by `_maf_per_litre`; no new key or field.
- Mutants killed by R4: idle gate dropped (tests 3, 4), `>=` on rpm (1101 vs 1100 bound), `>` on coolant (70 bound), default rpm/coolant (None cases), rule left on `maf` (test 5).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (baseline, edits, gates, register) | 2026-12-10T16:14:47Z | 2026-12-10T16:19:42Z | 4.9 (295 s, `date -d` difference) | ABSENT (no context meter in this session) |
