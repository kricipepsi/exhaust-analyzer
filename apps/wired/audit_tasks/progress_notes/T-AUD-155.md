# T-AUD-155 progress note

Slice 6 of 6 of the v1 test retirement: tests 63-94 of `labs/comlab/tests/unit/test_fault_atlas_router.py`.

## Baseline (First action, 2026-12-06T23:22:35Z)

- Branch `fix/T-AUD-155`, HEAD `c28b22de`, `git status --porcelain` empty.
- COMLab suite: `543 passed in 9.99s`. **S = 543** (below P2 649 by the tests the earlier slices deleted). No failed or error count.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 before any edit: `SLICE FAIL T-AUD-155 32 error(s)` = P1.
- Step 2 before any edit: `use_v2_registry=False` at lines 71, 984, 1152, 1386; `execute_triage_loop` at line 7 (module
  docstring) and in the slice tests (lines 725-1578).

## Readiness challenge

- (a) Starting state matches the task: branch, clean tree, 543 passed (no failure), step 1 = P1 exactly.
- (b) Step 1 fails for the intended reason: each of the 30 V1_ONLY rows prints `V1_ONLY still defined`, and the 2
  SHARED rows print `takes the v1 fixture router`.
- (c) Independent count: `awk '/^## T-AUD-155/,0' codeaudit/v1_test_slices.md | grep -c "^| tests/"` = 32 rows (30 V1_ONLY,
  2 SHARED). So D + K = 32, D >= 30, K <= 2, and step 3 expects N = 543 - D exactly (only this file changes).
- (d) No contradiction prevents implementation. One gap, recorded below: step 2 also matches the module docstring line 7.
- (e) Teach-back: I delete the 30 V1_ONLY tests, move the 2 SHARED tests to `router_v2` and keep each only if it passes
  unchanged, then remove the v1 fixture `router`, the v1 helper routers and imports that nothing uses any more. Done is
  step 1 `SLICE OK T-AUD-155 deleted D kept K`, step 2 printing nothing, and step 3 `N passed` with `S - N >= D`.

## Assumptions worked past

- Step 2 greps `execute_triage_loop` over all of `tests`, and the module docstring of `test_fault_atlas_router.py`
  (line 7, `- execute_triage_loop() 5-phase walk + confidence scoring`) matches it. That line is not a test, and R3's
  "change no other test" does not cover it. I delete that docstring line, because no test of the file covers
  `execute_triage_loop` after this slice. Reviewer can restore it with one line if wrong; no data loss.
- Section banners (`# ===` comment blocks) whose section has no test left are deleted with the tests. Banners that still
  head a kept test stay.
- `router_module` is now unused in the file (its only readers were the deleted tests of this file). No other file
  imports it from this module: `rg -n "from tests.unit.test_fault_atlas_router import" labs` shows only `_make_request`
  and `_sanitized`. R2a still says "never delete", so I keep the import and add `# noqa: F401  # kept per T-AUD-155 R2a`
  to keep the file ruff-clean, as it was at HEAD. T-AUD-148 can drop it. SOFT, no blocker file: one line, reviewer can
  revert.

## Decisions (32 tests)

| # | test | class | decision | failure line |
|---|---|---|---|---|
| 1 | `test_merge_siblings_deduplicates` | V1_ONLY | DELETED | |
| 2 | `test_resolve_pid_known` | V1_ONLY | DELETED | |
| 3 | `test_resolve_o2_pids_from_obd_freeze_frame_pids` | V1_ONLY | DELETED | |
| 4 | `test_resolve_pid_falls_back_to_dtc_freeze_frame_when_obd_mirror_missing` | V1_ONLY | DELETED | |
| 5 | `test_resolve_pid_manifold_vacuum` | V1_ONLY | DELETED | |
| 6 | `test_resolve_pid_none_when_missing` | V1_ONLY | DELETED | |
| 7 | `test_resolve_pid_unknown_returns_none` | V1_ONLY | DELETED | |
| 8 | `test_build_differential_siblings_from_kg_node` | SHARED | KEPT (on `router_v2`, passed) | |
| 9 | `test_catalyst_failure_family_routes` | V1_ONLY | DELETED | |
| 10 | `test_exhaust_leak_family_routes` | V1_ONLY | DELETED | |
| 11 | `test_ignition_fault_family_routes` | V1_ONLY | DELETED | |
| 12 | `test_rich_misfire_routes_to_misfire_family` | V1_ONLY | DELETED | |
| 13 | `test_vvt_failure_routes_to_cam_timing` | V1_ONLY | DELETED | |
| 14 | `test_threshold_miss_suppresses_low_confidence_winner` | V1_ONLY | DELETED | |
| 15 | `test_threshold_pass_when_score_at_or_above_boundary` | V1_ONLY | DELETED | |
| 16 | `TestModernFamiliesAbsentInScope::test_stripped_fault_ids_absent_from_live_router_registry` | SHARED | KEPT (on `router_v2`, passed) | |
| 17 | `TestModernFamiliesAbsentInScope::test_modern_family_not_top1_for_legacy_fixture` | V1_ONLY | DELETED | |
| 18 | `TestModernFamiliesAbsentInScope::test_modern_family_not_top1_for_adaptive_fixture` | V1_ONLY | DELETED | |
| 19 | `TestModernFamiliesAbsentInScope::test_legacy_in_scope_routing_unchanged` | V1_ONLY | DELETED | |
| 20 | `TestModernFamiliesAbsentInScope::test_adaptive_in_scope_routing_unchanged` | V1_ONLY | DELETED | |
| 21 | `test_misfire_loc_inert_when_off` | V1_ONLY | DELETED | |
| 22 | `test_misfire_loc_single_cylinder` | V1_ONLY | DELETED | |
| 23 | `test_misfire_loc_global` | V1_ONLY | DELETED | |
| 24 | `test_maf_lin_inert_when_off` | V1_ONLY | DELETED | |
| 25 | `test_maf_lin_drift_routes_lc002` | V1_ONLY | DELETED | |
| 26 | `test_maf_lin_component_routes_p0101` | V1_ONLY | DELETED | |
| 27 | `test_nostart_inert_when_off` | V1_ONLY | DELETED | |
| 28 | `test_nostart_no_aborted_inert` | V1_ONLY | DELETED | |
| 29 | `test_nostart_security_lockout` | V1_ONLY | DELETED | |
| 30 | `test_nostart_mechanical` | V1_ONLY | DELETED | |
| 31 | `test_nostart_helper_unavailable` | V1_ONLY | DELETED | |
| 32 | `test_nostart_helper_states` | V1_ONLY | DELETED | |

No DELETED-ON-V2. The 2 converted tests passed on v2 with no assert changed:
`pytest -q <test 8> <test 16>` → `2 passed in 0.53s`. Non-vacuous check: the v2 router has `len(registry) == 104`, and
`build_differential_siblings(kg.resolve("ERR-RM-001"))` returns 2 siblings.

Also removed (R3/R3a, no user left in the file): the fixture `router` (v1), the helper routers `_misfire_loc_router`,
`_maf_lin_router`, `_nostart_router`, the helper `_nostart_request` (only used by the deleted no-start tests), the
section banners of emptied sections (`_merge_differential_siblings`, `Per-family fixture routing`, `T-P6-9a`,
`T-P6-14`, `--- inert / invariant tests ---`, `--- activation tests ---`, `--- helper function unit tests ---`), the
docstring line 7, and the unused imports `datetime`, `timezone`, `_no_start_branch`, `_resolve_pid`,
`UserInputEchoAudit`. `_make_request`, `_sanitized`, `_RecordingTracer`, `router_module` stay (R2a).
`test_nostart_schema_roundtrip` (not in the slice) is unchanged.

## VERIFICATION GATE

```
# 1.
deleted tests/unit/test_fault_atlas_router.py::test_merge_siblings_deduplicates (V1_ONLY)
... (30 deleted, 2 kept lines; full list in the table above)
kept tests/unit/test_fault_atlas_router.py::test_build_differential_siblings_from_kg_node (SHARED)
kept tests/unit/test_fault_atlas_router.py::TestModernFamiliesAbsentInScope::test_stripped_fault_ids_absent_from_live_router_registry (SHARED)
SLICE OK T-AUD-155 deleted 30 kept 2
# 2.
(no output; rg exit 1)
# 3.
513 passed in 9.08s
 M labs/comlab/tests/unit/test_fault_atlas_router.py      <- before commit
?? apps/wired/audit_tasks/progress_notes/T-AUD-155.md
```

- Step 1: `SLICE OK T-AUD-155 deleted 30 kept 2`, D + K = 32, no `ERROR` line. The previous failure
  `SLICE FAIL T-AUD-155 32 error(s)` (P1) is gone.
- Step 2: no output. The previous hits (lines 7, 71, 984, 1152, 1386 and the `execute_triage_loop` calls) are gone.
- Step 3: `513 passed`, no failed/error/skipped. S - N = 543 - 513 = 30 = D (expected exactly D, readiness (c)).
- After commit `f1c36399`, `git status --porcelain` shows only the note and the RESULT.

## CODE REVIEW

- Scope: one file changed, `labs/comlab/tests/unit/test_fault_atlas_router.py` (5+/983−). Every line traces to
  R1/R2/R2a/R3/R3a or the two recorded assumptions.
- `py -m py_compile`: OK. `py -m ruff check`: `All checks passed!` (HEAD copy also clean).
- `py -m ruff check --select S`: 64 × S101 (pytest `assert`), against 173 × S101 on HEAD `c28b22de`; no other rule.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: 6 errors, the same 6 as the HEAD copy
  (`No parameter named "maf_status"/"map_status"`, in `_make_request` and the two OBD payload tests). Pre-existing; not
  touched.
- Anti-orphan: no new name. `router_v2` already existed; now also read by the 2 kept tests.
- Other importers of this module (`_make_request`, `_sanitized`) still pass in step 3.
- Repo-wide gates: none per the task. Import sanity, `baseline.sh`, `isolation.py`: NOT RUN (task names no repo-wide
  gate; no production file changed).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + readiness + edit + verify + commit | 2026-12-06T23:22:35Z | 2026-12-06T23:25:52Z | 3.3 | ABSENT (no context meter in this session) |
