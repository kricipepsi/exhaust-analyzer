# Progress Note — T-AUD-756

## Baseline (`### First action ###`)

- UTC start: `2026-12-18T19:09:12Z`
- Branch: `agy/T-AUD-756` (expected per lane override; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `fc640122`
- `git status --porcelain`: empty
- Preconditions: `checked` (`labs/comlab/docs/COMLab_BDD.md`, `audit/scratch/D2/d2_bdd_trace.py` present)
- `comlab.__file__`: `C:\4DApp\.agy\T-AUD-756\labs\comlab\comlab\__init__.py`

Baseline Verification step 1 (`d2_bdd_trace.py comlab` filtered to `^ORPHAN|^RESULT`, cut to 90 chars):

```text
ORPHAN    COMLab_BDD.md:58 'An air-metering strategy inconsistent with its sensors is reje
ORPHAN    COMLab_BDD.md:64 'A downstream trim role without a downstream sensor is rejected
ORPHAN    COMLab_BDD.md:98 'A non-start engine does not abort on missing gas data' keys=['
ORPHAN    COMLab_BDD.md:130 'Unread symptom fields route nothing' keys=['route_symptom({})
ORPHAN    COMLab_BDD.md:223 'A second operating point promotes the delta-matched family' k
ORPHAN    COMLab_BDD.md:229 'Without a second frame the path is single-point' keys=['SINGL
ORPHAN    COMLab_BDD.md:253 'VE evidence is gated to valid cross-checks' keys=['FAULT_MAF_
ORPHAN    COMLab_BDD.md:258 'Trim evidence is suppressed outside closed loop' keys=['OL_FA
ORPHAN    COMLab_BDD.md:263 'Trim analytics blocked upstream are not used' keys=['trim_ana
ORPHAN    COMLab_BDD.md:275 'Railed sensors with broken bank symmetry flag an ECU hardware
ORPHAN    COMLab_BDD.md:282 'Plausible sensor values report no ECU hardware fault' keys=['
ORPHAN    COMLab_BDD.md:300 'A legacy car without a scanner degrades to gas-dominant' keys
```

(Unfiltered summary line: `scenarios=33 orphans=12`.)

## Readiness Challenge

- **(a) Starting state matches task:** Yes — clean worktree on `agy/T-AUD-756` at `BASE=fc640122`, preconditions `checked`, and all 8 target scenarios appear as `ORPHAN` in `d2_bdd_trace.py comlab` (shifted -39 lines from `ffdc5aa1` due to T-AUD-718: lines 223, 229, 253, 258, 263, 275, 282, 300).
- **(b) Test fails for intended reason:** Yes — `d2_bdd_trace.py comlab` reports `ORPHAN` for all 8 scenarios because 5 live behaviours lack a test in `labs/comlab/tests/` containing the trace keys and 3 scenarios (:253, :275, :282) describe deleted v1 modules (`ve_validity` gate from T-AUD-186 and `ecu_hardware_checker` from T-AUD-188).
- **(c) Independently derived decisive expected value compared with test:** Verified directly against `comlab/analytics/delta_engine.py`, `comlab/core/lab_pipeline_aggregator.py`, and `registry/integration_shim.py`: (1) `DeltaEngine.compute_delta_signature` + `LabPipelineAggregator(enable_delta_v2=True)` promotes delta-matched family (`mechanical_wear` / `MW-001` or `lean_condition` / `LC-001`); (2) without `second_operating_point`, `DeltaSignature.degradation_mode == "SINGLE_POINT"` while `execution_meta.degradation_mode == "FULL_FUSION"` (!= `"SINGLE_POINT"`) and verdict matches single-point; (3) `fuel_system_status="OL_FAULT"` causes `_open_loop` to return `True` and `_resolve_pid_from_payload` to return `None` for live/FF trims; (4) `trim_analytics_gate="ENGINE_COLD"` causes `_trims_blocked` to return `True` and `_resolve_pid_from_payload` to return `None` for live trims; (5) `HORIZON_LEGACY` with `obd_live_data=None` yields `degradation_mode == "GAS_DOMINANT"` with a chemistry-based verdict; (6) VE gate (`ve_validity`/`FAULT_MAF_CONTAMINATION`) and ECU hardware checker (`is_ecu_hardware_fault`) have zero code readers in `comlab/` and `registry/`.
- **(d) No contradiction or missing decision prevents implementation:** None — all 5 live scenarios match current code without contradiction (R2 not triggered), and the 3 retired scenarios have explicit deletion provenance (T-AUD-186, T-AUD-188).
- **(e) Teach-back:** Deliver `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py` covering the 5 live scenarios (with their trace keys and mutation-verified assertions) and update `labs/comlab/docs/COMLab_BDD.md` to link that test file and retire the 3 deleted-module scenarios. The decisive check is `d2_bdd_trace.py comlab` emitting zero `ORPHAN` lines for these 8 titles and `pytest -p no:cacheprovider -q registry tests` passing cleanly.

## Assumptions worked past

1. **Line-number shift from `ffdc5aa1`:** T-AUD-718 removed 39 lines above line 262, shifting the 8 target scenarios from 262, 268, 292, 297, 302, 314, 321, 339 to 223, 229, 253, 258, 263, 275, 282, 300. All 8 titles match verbatim.
2. **Pre-existing out-of-scope orphan at `:130`:** `COMLab_BDD.md:130 'Unread symptom fields route nothing'` is already `ORPHAN` at `BASE=fc640122` and is out of scope for T-AUD-756, so after resolving these 8 scenarios `orphans` will be 4 (the 3 held rows `:58`, `:64`, `:98` plus `:130`).
3. **Lane overrides (`T-AUD-756.go.txt`):** Running in worktree `C:\4DApp\.agy\T-AUD-756` on `agy/T-AUD-756`; no git commit/push/switch/checkout; `PYTHONPATH` set to worktree `labs/comlab` without `-I`; `git restore` used if `case_library.html` is dirtied.

## Mutation checks (R4)

Each of the 5 new tests in `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py` was verified to fail (`AssertionError`) when its asserted value was mutated:

1. `test_second_operating_point_promotes_delta_matched_family`: mutated `fault_family == "lean_condition"` -> `"vacuum_leak"` → KILLED (`AssertionError`).
2. `test_without_second_frame_path_is_single_point`: mutated `degradation_mode == "FULL_FUSION"` -> `"GAS_DOMINANT"` → KILLED (`AssertionError`).
3. `test_trim_evidence_suppressed_outside_closed_loop`: mutated `_resolve_pid_from_payload(open_loop_payload, "shrtft1") is None` -> `== 18.0` → KILLED (`AssertionError`).
4. `test_trim_analytics_blocked_upstream_are_not_used`: mutated `_resolve_pid_from_payload(blocked_payload, "shrtft1") is None` -> `== 18.0` → KILLED (`AssertionError`).
5. `test_legacy_car_without_scanner_degrades_to_gas_dominant`: mutated `degradation_mode == "GAS_DOMINANT"` -> `"FULL_FUSION"` → KILLED (`AssertionError`).

## VERIFICATION GATE

- Verdict: `CLEAN`
- `py_compile` (`labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`): PASS (exit 0)
- `ruff check` (`labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`): PASS (`All checks passed!`, exit 0; `--select S` flagged only `S101` pytest `assert` statements, zero security defects)
- `pyright` (`labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`): PASS (`0 errors, 0 warnings, 0 informations`, exit 0)
- Step 1 (`d2_bdd_trace.py comlab`): PASS — zero `ORPHAN` lines for the 8 in-scope scenarios; all 5 live scenarios report `COVERED` (`live=1`) in `unit/test_t_aud_756_bdd_orphans.py`; remaining `orphans=4` are out-of-scope (`:58`, `:64`, `:98` held; `:130` pre-existing).
- Step 2 (`pytest -p no:cacheprovider -q registry tests` from `labs/comlab`): PASS (`1309 passed, 5 skipped in 11.74s`, exit 0); `labs/comlab/registry/docs/case_library.html` restored via `git restore`.
- Step 3 (`git status --porcelain`): PASS — only the 4 files in `### Files to touch ###`.

## CODE REVIEW

- **Scope (BLOCKING):** CLEAN — only `labs/comlab/docs/COMLab_BDD.md` (the 8 target scenarios and their feature `*Tests:` lines), `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`, this progress note, and `RESULT_T-AUD-756.md` were touched.
- **Contracts (BLOCKING):** CLEAN — no production schemas or payloads changed; tests exercise live `DeltaEngine`, `LabPipelineAggregator`, and `registry.integration_shim` contracts.
- **Provenance (BLOCKING):** CLEAN — `engine_rpm=4000` carries `# wiki: delta-relations/01`.
- **Boundaries (BLOCKING):** CLEAN — no cross-lab imports; all imports stay inside `labs/comlab`.
- **Tests:** CLEAN — 5 unit tests, no network, all 5 mutation-verified (R4).
- **Structural craft (WARNING):** CLEAN — self-contained Pydantic request builders matching `test_t_aud_718_bdd_orphans.py`.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T19:09:12Z | 2026-12-18T19:13:46Z | 4.6 | ABSENT |
