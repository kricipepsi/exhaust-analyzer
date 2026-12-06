# T-AUD-153 progress note — v1 test retirement, slice 4 (tests 1-31 of test_fault_atlas_router.py)

## Readiness

- (a) Starting state matches the task: `git branch --show-current` = `fix/T-AUD-153`; `git status --porcelain` empty;
  HEAD `d2e3b1ac` (Ledger: T-AUD-152 accepted). COMLab suite `574 passed in 10.37s` → start count **S = 574**
  (649 P2 minus the earlier slices' deletions); no failed or error count. Preconditions printed `checked`, no `MISSING`.
- (b) Step 1 fails for the intended reason: `SLICE FAIL T-AUD-153 8 error(s)` (= P1): 5 SHARED tests "take the v1
  fixture `router`", 3 V1_ONLY tests "still defined". The 23 `TestOperatorEvaluator` tests already print `kept`
  (they call the static `FaultAtlasRouter.evaluate_operator`, `comlab/core/fault_atlas_router.py:794-795`, and build
  no router).
- (c) Independent expected value: `_load_registry()` sets `self.registry` and `self._remediation_map`
  (`fault_atlas_router.py:675-680`) whatever the flag, and `generate_remediation` (`:1949`) reads only the map, so the
  5 fixture SHARED tests should pass on v2 → expected `deleted 3 kept 28`, and N = 574 − 3 = **571**.
- (d) No contradiction prevents implementation: R1/R2/R2a/R3 fix every decision; all writes are in
  `### Files to touch ###`.
- (e) Teach-back: delete the 3 V1_ONLY `_prune_candidates` tests, add a module fixture `router_v2` beside `router` and
  move the 5 fixture SHARED tests onto it, leaving the 23 static-method tests and the `router` fixture (later slices use
  it) untouched. Done is step 1 printing `SLICE OK T-AUD-153 deleted 3 kept 28`, step 2 printing `0`, and step 3
  all-passed with S − N ≥ 3.

### Assumptions worked past

- The 23 `TestOperatorEvaluator` tests are SHARED but reach no v1 switch: `evaluate_operator` is a `@staticmethod` on
  the one class that holds both paths. There is nothing to convert, so they are KEPT unchanged; they ran and passed in
  the baseline suite.
- Goal says step 2 prints "nothing"; Success criterion 2 and `### Verification ###` say `0` (`grep -c` prints `0` on
  no match). Read as `0`.
- The First action's expected block shows `649 passed`, but the line under it says S is below P2 by the earlier
  slices' deletions. The measured 574 agrees with that line (T-AUD-152 note: N = 574). Not a stop.
- `router` stays: later-slice tests still take it (for example `test_triage_loop_egr_valve_legacy`). R3 keeps it.

## Decisions — the 31 tests (all in `tests/unit/test_fault_atlas_router.py`)

| # | test | class | decision | v2 failure line |
|---|---|---|---|---|
| 1 | `test_load_registry_populates_rules` | SHARED | KEPT (on `router_v2`) | — |
| 2 | `test_registry_rules_are_parsed` | SHARED | KEPT (on `router_v2`) | — |
| 3 | `test_registry_remediation_map_loaded` | SHARED | KEPT (on `router_v2`) | — |
| 4 | `test_generate_remediation_returns_string` | SHARED | KEPT (on `router_v2`) | — |
| 5 | `test_generate_remediation_unknown_returns_empty` | SHARED | KEPT (on `router_v2`) | — |
| 6 | `TestOperatorEvaluator::test_equals_match` | SHARED | KEPT (unchanged, static) | — |
| 7 | `TestOperatorEvaluator::test_equals_mismatch` | SHARED | KEPT (unchanged, static) | — |
| 8 | `TestOperatorEvaluator::test_in_range_inside` | SHARED | KEPT (unchanged, static) | — |
| 9 | `TestOperatorEvaluator::test_in_range_below` | SHARED | KEPT (unchanged, static) | — |
| 10 | `TestOperatorEvaluator::test_in_range_above` | SHARED | KEPT (unchanged, static) | — |
| 11 | `TestOperatorEvaluator::test_in_range_boundary` | SHARED | KEPT (unchanged, static) | — |
| 12 | `TestOperatorEvaluator::test_greater_than_true` | SHARED | KEPT (unchanged, static) | — |
| 13 | `TestOperatorEvaluator::test_greater_than_false` | SHARED | KEPT (unchanged, static) | — |
| 14 | `TestOperatorEvaluator::test_greater_than_equal_is_false` | SHARED | KEPT (unchanged, static) | — |
| 15 | `TestOperatorEvaluator::test_less_than_true` | SHARED | KEPT (unchanged, static) | — |
| 16 | `TestOperatorEvaluator::test_less_than_false` | SHARED | KEPT (unchanged, static) | — |
| 17 | `TestOperatorEvaluator::test_less_than_or_equal_match` | SHARED | KEPT (unchanged, static) | — |
| 18 | `TestOperatorEvaluator::test_less_than_or_equal_below` | SHARED | KEPT (unchanged, static) | — |
| 19 | `TestOperatorEvaluator::test_less_than_or_equal_above` | SHARED | KEPT (unchanged, static) | — |
| 20 | `TestOperatorEvaluator::test_greater_than_or_equal_match` | SHARED | KEPT (unchanged, static) | — |
| 21 | `TestOperatorEvaluator::test_greater_than_or_equal_above` | SHARED | KEPT (unchanged, static) | — |
| 22 | `TestOperatorEvaluator::test_greater_than_or_equal_below` | SHARED | KEPT (unchanged, static) | — |
| 23 | `TestOperatorEvaluator::test_deviates_from_target_scalar` | SHARED | KEPT (unchanged, static) | — |
| 24 | `TestOperatorEvaluator::test_deviates_from_target_within_tolerance` | SHARED | KEPT (unchanged, static) | — |
| 25 | `TestOperatorEvaluator::test_deviates_from_target_explicit_tolerance` | SHARED | KEPT (unchanged, static) | — |
| 26 | `TestOperatorEvaluator::test_none_runtime_value_returns_false` | SHARED | KEPT (unchanged, static) | — |
| 27 | `TestOperatorEvaluator::test_unknown_operator_returns_false` | SHARED | KEPT (unchanged, static) | — |
| 28 | `TestOperatorEvaluator::test_list_runtime_value_returns_false` | SHARED | KEPT (unchanged, static) | — |
| 29 | `test_prune_removes_wrong_horizon` | V1_ONLY | DELETED | — |
| 30 | `test_prune_keeps_matching_horizon` | V1_ONLY | DELETED | — |
| 31 | `test_prune_removes_wrong_chemistry` | V1_ONLY | DELETED | — |

D = 3, K = 28, DELETED-ON-V2 = 0. Converted tests 1-5 passed on v2:
`pytest -q tests/unit/test_fault_atlas_router.py -k "registry or remediation or TestOperatorEvaluator"` → `31 passed,
69 deselected` (the 5 converted, the 23 static and 3 later-slice tests whose names hold `registry`).

Edit: add module fixture `router_v2` beside `router` (the T-AUD-152 form, R2a), rename the parameter in tests 1-5, and
delete the `_prune_candidates` section (header and 3 tests). No assert changed. `router` stays (later slices use it).
No import or helper became unused (R3): `RegistryRow`, `FaultAtlasKG` and `PowerLossAnalytics` still have users.
Commit `017c637a` on `fix/T-AUD-153`.

## VERIFICATION GATE

```
# 1.
deleted tests/unit/test_fault_atlas_router.py::test_prune_keeps_matching_horizon (V1_ONLY)
deleted tests/unit/test_fault_atlas_router.py::test_prune_removes_wrong_chemistry (V1_ONLY)
SLICE OK T-AUD-153 deleted 3 kept 28
# 2.
0
# 3.
571 passed in 9.75s
?? apps/wired/audit_tasks/progress_notes/T-AUD-153.md
```
- Step 1: `SLICE OK` (was `SLICE FAIL T-AUD-153 8 error(s)`, P1); D + K = 31; no `ERROR` line.
- Step 2: `0` (was 8).
- Step 3: N = 571, no failed/error/skipped; S − N = 574 − 571 = 3 ≥ D = 3. Matches the readiness (c) value.
- Status: only the note (and later the RESULT) are untracked; the test edit is committed.

Verdict: **CLEAN**.

## CODE REVIEW

- Scope: one file changed, `labs/comlab/tests/unit/test_fault_atlas_router.py` (17+/53−). Every line traces to R1/R2a.
- `py -m py_compile`: OK. `py -m ruff check`: `All checks passed!`.
- `py -m ruff check --select S`: 264 × S101 (pytest `assert`), against 267 × S101 on HEAD `d2e3b1ac`; no other rule.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: 6 errors, the same 6 as on the HEAD copy
  (`No parameter named "maf_status"/"map_status"`, now lines 1331-1369, outside this slice). Pre-existing; not touched.
- Anti-orphan: `router_v2` is read by tests 1-5 in the same file.
- Repo-wide gates: none per the task (tests-only change). Import sanity, `baseline.sh`, `isolation.py`: NOT RUN (task
  names no repo-wide gate; no production file changed).

Verdict: **CLEAN**.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → verification and note | 2026-12-06T23:08:58Z | 2026-12-06T23:11:21Z | 2.4 | ABSENT (no context meter in this session) |

Minutes computed with `$PY -c` from the two `date -u +%FT%TZ` reads. Within the 25 min estimate; the 40 min stop rule
was not reached.
