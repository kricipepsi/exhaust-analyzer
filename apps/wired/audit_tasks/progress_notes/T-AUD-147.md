# T-AUD-147 — progress note (v1 retirement, slice 1: the four COMLab e2e files)

## Baseline (2026-12-06T22:42:14Z)

- `git branch --show-current` → `fix/T-AUD-147`; `git status --porcelain` → empty.
- First action pytest (`labs/comlab`, `-q tests`) → `649 passed in 12.22s`. **S = 649** (equals P2).
- Preconditions loop → `checked`, no `MISSING` line.
- Step 1 (`v1_slice_check.py T-AUD-147 | tail -3`) → last line `SLICE FAIL T-AUD-147 23 error(s)` (equals P1).
- Step 2 (`rg` v1 switch in `tests/e2e`) → 23 hits over the four files.

## Readiness

- (a) Starting state matches the task: branch `fix/T-AUD-147`, clean tree, 649 passed, P1 reproduced exactly.
- (b) The gate fails for the intended reason: every one of the 23 slice tests is reported as an `ERROR` by the
  checker because it is still defined (V1_ONLY/MIXED) or its body still names the v1 switch (SHARED).
- (c) Independently derived expected value: D = 17 (16 V1_ONLY + 1 MIXED) + the SHARED tests that fail on v2;
  K = SHARED tests that pass on v2; D + K = 23 (6 SHARED). Step 3 must give N = 649 - D (no test outside the slice
  changes), which satisfies `S - N >= D` with equality.
- (d) No contradiction: all 8 tests of `test_diagnostic_engine.py` are in the slice (grep of `^def test_` → 8 lines,
  all V1_ONLY), so R1 deletes the whole file. Every write is in `### Files to touch ###`.
- (e) Teach-back: delete the 17 V1_ONLY/MIXED tests (and the whole diagnostic-engine file), convert the 6 SHARED tests
  to the default v2 aggregator and keep those that pass, deleting those that fail; remove helpers and imports left
  unused. The decisive check is the slice checker printing `SLICE OK T-AUD-147 deleted D kept K` with D + K = 23, no
  v1 switch left in `tests/e2e`, and the COMLab suite green at 649 - D.

## Assumptions worked past

- R3 in `test_delta_router_wiring.py`: `_aggregator`, `_controlled_registry`, `_RecordingSpan`, `_RecordingTracer`
  are used only by the three deleted tests, so they go; then the imports `router_module` and `RegistryRow` have no
  user left and go. The v2 tests use none of them.
- `test_real_routing.py`: `_o2_circuit_dtc` and the section banners `ERR-SF-002 …`, `ERR-SF-001 …` and
  `Precedence …` belonged only to deleted tests, so they go (R3). The module docstrings of `test_real_routing.py`
  and `test_pipeline_round_trip.py` still describe the old v1 subject; they are not tests, and R3 says change
  nothing else, so they stay unchanged.
- R2 conversion: dropped the `use_v2_registry=False` argument (the default is v2). No assert, fixture or other
  argument changed (`enable_vpwr_gate=True` stays).

## Decisions — the 23 slice tests

| # | file | test | class | decision | failure line |
|---|---|---|---|---|---|
| 1 | test_delta_router_wiring.py | `test_delta_single_point_regression` | V1_ONLY | DELETED | — |
| 2 | test_delta_router_wiring.py | `test_delta_two_point_activation` | V1_ONLY | DELETED | — |
| 3 | test_delta_router_wiring.py | `test_delta_parity_v1_and_v2` | MIXED | DELETED | — |
| 4 | test_diagnostic_engine.py | `test_e2e_exhaust_leak_manifold_gasket` | V1_ONLY | DELETED (file deleted) | — |
| 5 | test_diagnostic_engine.py | `test_e2e_catalyst_efficiency_below_threshold` | V1_ONLY | DELETED (file deleted) | — |
| 6 | test_diagnostic_engine.py | `test_e2e_ignition_fault_coil_driver` | V1_ONLY | DELETED (file deleted) | — |
| 7 | test_diagnostic_engine.py | `test_e2e_rich_mixture_hpfp_seal_leak` | V1_ONLY | DELETED (file deleted) | — |
| 8 | test_diagnostic_engine.py | `test_e2e_misfire_coil_insulation_arc` | V1_ONLY | DELETED (file deleted) | — |
| 9 | test_diagnostic_engine.py | `test_e2e_lean_condition_egr_stuck_open` | V1_ONLY | DELETED (file deleted) | — |
| 10 | test_diagnostic_engine.py | `test_e2e_mechanical_wear_head_gasket` | V1_ONLY | DELETED (file deleted) | — |
| 11 | test_diagnostic_engine.py | `test_e2e_cam_timing_chain_stretch` | V1_ONLY | DELETED (file deleted) | — |
| 12 | test_pipeline_round_trip.py | `test_pipeline_real_routing_diagnoses_fault` | V1_ONLY | DELETED | — |
| 13 | test_pipeline_round_trip.py | `test_pipeline_real_routing_no_fault_optimal_health` | V1_ONLY | DELETED | — |
| 14 | test_pipeline_round_trip.py | `test_pipeline_real_routing_echo_audit` | SHARED | KEPT | — |
| 15 | test_pipeline_round_trip.py | `test_pipeline_override_fault_enrichment_populated` | SHARED | KEPT | — |
| 16 | test_pipeline_round_trip.py | `test_pipeline_override_differential_siblings` | SHARED | KEPT | — |
| 17 | test_pipeline_round_trip.py | `test_pipeline_override_degraded_unknown_fault` | SHARED | KEPT | — |
| 18 | test_real_routing.py | `test_sensor_fault_o2_fixed_voltage_via_routing_tag` | V1_ONLY | DELETED | — |
| 19 | test_real_routing.py | `test_sensor_fault_o2_lazy_via_perception_biased_high` | V1_ONLY | DELETED | — |
| 20 | test_real_routing.py | `test_sensor_fault_o2_lazy_via_perception_biased_low` | V1_ONLY | DELETED | — |
| 21 | test_real_routing.py | `test_vpwr_default_off_full_pipeline_matches_baseline` | SHARED | KEPT | — |
| 22 | test_real_routing.py | `test_vpwr_enabled_full_pipeline_suppresses_sensor_bias` | SHARED | KEPT | — |
| 23 | test_real_routing.py | `test_sensor_fault_o2_fixed_voltage_beats_lazy_when_dtc_present` | V1_ONLY | DELETED | — |

R2 run (the six converted SHARED tests, by node id, from `labs/comlab`):
`PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q <6 node ids>` → `6 passed in 0.60s`. No test is
DELETED-ON-V2. D = 17, K = 6.

## VERIFICATION GATE

Run from `C:/4DApp/repo/labs/comlab` after commit `896cf8e9`, 2026-12-06T22:44Z.
- Step 1: `v1_slice_check.py T-AUD-147` → 23 lines (17 `deleted`, 6 `kept`, no `ERROR`), last line
  `SLICE OK T-AUD-147 deleted 17 kept 6`, exit 0. Previous failure `SLICE FAIL T-AUD-147 23 error(s)` is gone.
- Step 2: `rg -n "use_v2_registry=False|USE_V2_REGISTRY.{0,4}0|execute_triage_loop" tests/e2e` → no output, exit 1.
  Previous 23 hits are gone.
- Step 3: `pytest -p no:cacheprovider -q tests | tail -1` → `632 passed in 10.61s` (no failed, error or skipped).
  S − N = 649 − 632 = 17 = D.
- `git status --porcelain` → only `?? apps/wired/audit_tasks/progress_notes/T-AUD-147.md` (the RESULT is written
  after this run).
- Inner loop on the 3 kept files: `py_compile` OK; `py -m ruff check` → `All checks passed!`;
  `py -m ruff check --select S` → 38 × S101 (`assert` in pytest tests; every test file has it, no other rule);
  `py -m pyright --pythonpath …` → 8 errors, all `"mock_*_lab" is unknown import symbol` on the `tests.fixtures`
  import line. Pre-existing: the HEAD versions of the same three files give the same 8 errors (11 with the deleted
  file).

## CODE REVIEW

- Diff `git show --stat HEAD`: 4 files, 6 insertions, 526 deletions. Every insertion is a `LabPipelineAggregator(…)`
  call with `use_v2_registry=False` removed (4 lines in `test_pipeline_round_trip.py`, 2 lines in
  `test_real_routing.py`), plus one removed `use_v2_registry=False,` argument line in `test_real_routing.py`. No assert, fixture value or other test changed.
- Removed helpers/imports have no remaining user in their file (ruff F401/F811 clean; pyright reports no new
  undefined name). The v2 tests in `test_delta_router_wiring.py` (4 tests) still run: they are part of the 632.
- Process note: for the pyright HEAD comparison I wrote 4 `*.headcheck.py` scratch copies into `tests/e2e` for
  a few seconds and deleted them in the same command (`git status --porcelain` afterwards showed only the task's
  changes). They should have gone under `C:/4DApp/recheck/`; recorded here for the reviewer.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline, readiness, edits, verification, note, RESULT | 2026-12-06T22:42:14Z | 2026-12-06T22:45:44Z | 3.5 | ABSENT (no context meter exposed) |

Minutes computed with a `datetime` one-liner from the two `date -u +%FT%TZ` readings.

## Post-verification finding (for the reviewer)

`test_vpwr_enabled_full_pipeline_suppresses_sensor_bias` (KEPT): on v2, codes have no `ERR-` prefix, so its assert
`fault_code != "ERR-SF-001"` cannot fail. A one-off run of the test's scenario gave: no gate → `SF-002`; with the gate →
`SF-002`, bias verdict `None`. The `o2_sensor_bias_verdict is None` assert still tests the gate. R2 forbids changing an
assert, so the test stays as it is.
