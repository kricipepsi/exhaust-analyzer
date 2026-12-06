# T-AUD-154 progress note — v1 test retirement, slice 5 (tests 32-62 of `test_fault_atlas_router.py`)

## Readiness

- (a) Starting state matches: `git -C C:/4DApp/repo branch --show-current` → `fix/T-AUD-154`; `git status --porcelain`
  → empty; First action pytest → `571 passed in 10.33s`. **S = 571** (P2 649 minus the earlier slices' deletions).
  Preconditions → `checked`, no `MISSING`.
- (b) Step 1 fails for the intended reason: `SLICE FAIL T-AUD-154 31 error(s)` (= P1); every line is "still defined"
  or "takes the v1 fixture `router`" / "body names the v1 switch".
- (c) Independent expectation: 23 V1_ONLY deleted by R1. 8 SHARED: `test_perception_axis_still_live` (drop
  `use_v2_registry=False` from `LabPipelineAggregator`), 4 `test_route_*` (move to `router_v2`), 3
  `test_catalyst_override_*` (see A1). Decided by the run, so D in [23, 31], K = 31 − D, and N = 571 − D.
- (d) No hard contradiction. One soft one (A1), recorded in `T-AUD-154.blocker.json`.
- (e) Teach-back: delete the 23 V1_ONLY tests and the helpers only they use, and move the 8 SHARED tests onto the v2
  path, keeping each that passes and deleting each that fails. The check is step 1 printing `SLICE OK T-AUD-154
  deleted D kept K` with D + K = 31, step 2 printing `0`, and the COMLab suite green at 571 − D.

## Assumptions worked past

- A1 (SOFT, CONTRADICTION, in the blocker JSON): the 3 SHARED `test_catalyst_override_*` tests build their `verdict`
  argument with `router.execute_triage_loop(...)`. The checker regex (`v1_slice_check.py:14`) counts
  `execute_triage_loop` as a v1 switch, so a fixture-only conversion (R2) that passes stays an ERROR at step 1.
  `apply_catalyst_damage_override` is live on v2 (`fault_atlas_router.py:2199-2208`) and does not read `verdict`;
  production v2 passes `None` there. Chosen: convert to `router_v2` and pass `None` as the verdict, as the production
  v2 call does; no assert changes. Keeps the only COMLab coverage of the v2 override. Cowork can revert to "delete".
- A2: the 3 helpers `_bank_fuse_router`, `_ecu_fuse_router`, `_o2_offset_router` and the imports
  `_bank_asymmetry_verdict`, `_ecu_fault_verdict`, `_resolve_o2_sensor_fault` are used only by this slice's deleted
  tests (grep over `labs/comlab`), so R3 deletes them. No other file imports them.
- A3: S − N = 571 − 543 = 28, D = 24. The 4 extra test IDs are parametrize cases of deleted tests:
  `test_triage_loop_catalyst_downstream_o2_boundary` (4 IDs) and `test_o2_offset_non_candidate_inert` (2 IDs).
  Settled by diffing `pytest --collect-only` IDs before and after (28 lines, all in this slice).
- A4: the `# execute_triage_loop — §4.2 step 5` section header went with its tests; `test_perception_axis_still_live`
  now follows the `TestOperatorEvaluator` section. The `_merge_differential_siblings` header stays, because
  `test_merge_siblings_deduplicates` (a later slice) is under it.

## Decisions — the 31 tests (all in `tests/unit/test_fault_atlas_router.py`)

| # | test | class | decision | first failure line (DELETED-ON-V2) |
|---|---|---|---|---|
| 1 | `test_triage_loop_egr_valve_legacy` | V1_ONLY | DELETED | — |
| 2 | `test_triage_loop_catalyst_downstream_o2_boundary` | V1_ONLY | DELETED | — |
| 3 | `test_triage_loop_hpfp_seal_leak_modern` | V1_ONLY | DELETED | — |
| 4 | `test_triage_loop_coil_arc_misfire` | V1_ONLY | DELETED | — |
| 5 | `test_triage_loop_catalyst_masking_rich` | V1_ONLY | DELETED | — |
| 6 | `test_triage_loop_no_match_returns_none_winner` | V1_ONLY | DELETED | — |
| 7 | `test_triage_loop_poa_signature_injects_tag` | V1_ONLY | DELETED | — |
| 8 | `test_triage_loop_dtc_require_match_blocks_when_no_match` | V1_ONLY | DELETED | — |
| 9 | `test_triage_loop_exhaust_leak_with_positive_ltft` | V1_ONLY | DELETED | — |
| 10 | `test_triage_loop_runner_ups_populated` | V1_ONLY | DELETED | — |
| 11 | `test_bank_fuse_inert_when_off` | V1_ONLY | DELETED | — |
| 12 | `test_bank_fuse_asymmetric_biases_family` | V1_ONLY | DELETED | — |
| 13 | `test_bank_fuse_legacy_caps_confidence` | V1_ONLY | DELETED | — |
| 14 | `test_ecu_fuse_inert_when_off` | V1_ONLY | DELETED | — |
| 15 | `test_ecu_fuse_promotes_ecu_fault` | V1_ONLY | DELETED | — |
| 16 | `test_ecu_fuse_rejects_real_lean` | V1_ONLY | DELETED | — |
| 17 | `test_ecu_fuse_rejects_asymmetric` | V1_ONLY | DELETED | — |
| 18 | `test_o2_offset_inert_when_off` | V1_ONLY | DELETED | — |
| 19 | `test_o2_offset_promotes_sensor_fault` | V1_ONLY | DELETED | — |
| 20 | `test_o2_offset_rejects_real_lean` | V1_ONLY | DELETED | — |
| 21 | `test_o2_offset_non_candidate_inert` | V1_ONLY | DELETED | — |
| 22 | `test_perception_axis_still_live` | SHARED | KEPT (`LabPipelineAggregator()`, default v2) | — |
| 23 | `test_catalyst_override_triggers_on_p030x_flashing` | SHARED | KEPT (on `router_v2`, verdict `None`, A1) | — |
| 24 | `test_catalyst_override_no_trigger_without_flashing` | SHARED | KEPT (on `router_v2`, verdict `None`, A1) | — |
| 25 | `test_catalyst_override_no_trigger_without_p030x` | SHARED | KEPT (on `router_v2`, verdict `None`, A1) | — |
| 26 | `test_route_returns_orchestrator_output` | SHARED | DELETED-ON-V2 | `E       AssertionError: assert False` at `assert result.diagnostic_verdict.is_fault_detected` (v2 returns `fault_code='OPTIMAL_HEALTH'`, `abstained=True`, `abstain_reason='no_rule'`) |
| 27 | `test_route_optimal_health_path` | SHARED | KEPT (on `router_v2`) | — |
| 28 | `test_route_populates_performance_analytics` | SHARED | KEPT (on `router_v2`) | — |
| 29 | `test_route_populates_fault_enrichment` | SHARED | KEPT (on `router_v2`) | — |
| 30 | `test_merge_siblings_caps_at_five` | V1_ONLY | DELETED | — |
| 31 | `test_merge_siblings_runtime_first` | V1_ONLY | DELETED | — |

Totals: DELETED 23, DELETED-ON-V2 1, KEPT 7 → D = 24, K = 7. R3 deletions: helpers `_bank_fuse_router`,
`_ecu_fuse_router`, `_o2_offset_router`; imports `_bank_asymmetry_verdict`, `_ecu_fault_verdict`,
`_resolve_o2_sensor_fault`. Kept (still used): `router` fixture (later slices), `router_v2`, `_make_request`,
`_sanitized`, `_RecordingTracer`, `router_module`, `aggregator_module`, `LabPipelineAggregator`.

## VERIFICATION GATE

```
# 1.
deleted tests/unit/test_fault_atlas_router.py::test_merge_siblings_caps_at_five (V1_ONLY)
deleted tests/unit/test_fault_atlas_router.py::test_merge_siblings_runtime_first (V1_ONLY)
SLICE OK T-AUD-154 deleted 24 kept 7
# 2.
0
# 3.
543 passed in 9.46s
?? apps/wired/audit_tasks/progress_notes/T-AUD-154.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-154.md
```
- Step 1: `SLICE OK` (was `SLICE FAIL T-AUD-154 31 error(s)`, P1); D + K = 24 + 7 = 31; no `ERROR` line.
- Step 2: `0` (was 31).
- Step 3: N = 543, no failed/error/skipped; S − N = 571 − 543 = 28 ≥ D = 24 (A3 explains the 4).
- Status: only the note, its blocker JSON (header-authorised) and later the RESULT are untracked; the test edit is
  committed (`5214cede`).

Verdict: **CLEAN**.

## CODE REVIEW

- Scope: one file changed, `labs/comlab/tests/unit/test_fault_atlas_router.py` (18+/767−). Every line traces to
  R1/R2/R2a/R3 or A1.
- `py -m py_compile`: OK. `py -m ruff check`: `All checks passed!`.
- `py -m ruff check --select S`: 173 × S101 (pytest `assert`), against 264 × S101 on HEAD `c650fdc6`; no other rule.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: 6 errors, the same 6 as on HEAD `c650fdc6`
  measured in place (`No parameter named "maf_status"/"map_status"`, in `_make_request` and later-slice tests).
  Pre-existing; not touched.
- Anti-orphan: no new name. `router_v2` already existed (T-AUD-153); now also read by tests 23-25, 27-29.
- Repo-wide gates: none per the task (tests-only change). Import sanity, `baseline.sh`, `isolation.py`: NOT RUN (task
  names no repo-wide gate; no production file changed).

Verdict: **CLEAN**.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (single session, plan NONE) | 2026-12-06T23:13:32Z | 2026-12-06T23:18:25Z | 4.9 (293 s, by `date -d` difference) | ABSENT (no context meter exposed) |

Stop rule 40 min: not reached.
