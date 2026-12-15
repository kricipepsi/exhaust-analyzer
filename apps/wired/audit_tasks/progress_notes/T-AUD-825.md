# T-AUD-825 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-825_logic_fix_horizon_injector_copy_825(2).md` (defect T-AUD-671 D12).
Branch `audit-T-AUD-fixes-20261211`. BASE `6f390eab`.

## Baseline (on BASE, 2026-12-14T23:06Z)

First action: branch `audit-T-AUD-fixes-20261211`, sha `6f390eab`. `git status --porcelain` shows only parallel-row
files (T-AUD-814 note, T-AUD-775 test, ecu_fault rules/tests, two apps/wired tests). Preconditions: `checked`, no MISSING.

```
# 1.
REPRO D12 aliased=True, modern_mask_empty=True, aggregator_modern_lambda_tol=0.02 vs isolated copy and consistent HORIZON_MODERN mask
# 2.
1159 passed, 5 skipped in 18.37s
# 3.
 M apps/wired/tests/test_t_coma_1_non_starter_family_gate.py
 M apps/wired/tests/test_t_coma_6_firing_predicate.py
 M labs/comlab/registry/rules/ecu_fault.json
 M labs/comlab/registry/tests/test_ecu_fault_rules.py
 M labs/comlab/registry/tests/test_no_fault_rules.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-814.md
?? labs/comlab/registry/tests/test_t_aud_775_d2_ef004_gating.py
```

Note: 1159 (not the 1152 of correction 01) includes the parallel rows' tests, as the task allows.

## Readiness

- (a) Starting state matches: branch and parallel-only dirt as expected; probe REPRO as the task states.
- (b) The NEW tests must fail on BASE: (a) because the MODERN path returns the shared `self._default_mask`
  (mutation leaks to call 2); (b) because the MODERN mask is `{}` so it has no `gas_lab_thresholds.lambda_tolerance`.
  Failure lines recorded below under Red gate.
- (c) Independent expected value: `eras_sensitivity_masks.yaml` line 47, `HORIZON_MODERN.gas_lab_thresholds.lambda_tolerance: 0.02`;
  the aggregator reads the same key via `_load_masks()` (`lab_pipeline_aggregator.py:198-203`), probe prints `0.02`. Test asserts 0.02.
- (d) No contradiction prevents implementation.
- (e) Teach-back: `from_vehicle_dna()` returns `copy.deepcopy(masks["horizons"][<horizon>])` for every horizon,
  MODERN included, so the context matches the aggregator's mask and never aliases the cache. Decisive check: probe D12
  prints `NOREPRO D12` and the new test (mutate, call again, unchanged; modern tol 0.02) passes.

## Signatures

`HorizonContextInjector.from_vehicle_dna(vehicle_dna: VehicleDNA) -> HorizonContext` — unchanged signature; raises
nothing new (missing horizon key still yields `{}`). Boundary cases: horizon key absent from YAML -> `{}` (new dict
each call); `horizons` absent -> `{}`.
Approach chosen: `copy.deepcopy` of the YAML entry (R1). Rejected: `MappingProxyType` (shallow; nested dicts still mutable,
and it changes the field type `dict[str, Any]`).

## Assumptions worked past

- `self._default_mask` in `__init__` becomes unread after the fix. `### Files to touch ###` allows `from_vehicle_dna`
  only, so it stays; recorded as a finding for Cowork (dead attribute, harmless).
- R3(a) asserts lambda tolerance 0.02, but the module's temp-YAML fixture has no `gas_lab_thresholds`. The renamed
  test uses the existing conftest `era_masks_path` fixture (the live YAML, as the aggregator uses) instead.

## Red gate (NEW tests on BASE code)

`cd labs/comlab && pytest -q tests/unit/test_t_aud_671_d12_injector_copy.py` before the fix: `2 failed`.
- (a) `AssertionError: assert '__mutation__' not in {... 'gas_lab_thresholds': {'lambda_tolerance': 99.0}, ... '__mutation__': True}` — the returned mask is the shared cached object.
- (b) `KeyError: 'gas_lab_thresholds'` — the MODERN mask is the empty `_default_mask`.
Mutant (R2): with `copy.deepcopy` removed, (a) fails again (`1 failed, 1 passed`); fix restored after.

## VERIFICATION GATE

```
# 1.
NOREPRO D12 aliased=False, modern_mask_empty=False
# 2.
1161 passed, 5 skipped in 15.67s      (base 1159 + 2 NEW tests; no failed, no error)
# 3. (after commit 1) only parallel-row files and this row's note/result remain
```
- py_compile: OK. `py -m ruff check`: All checks passed. `py -m pyright` (3 files): 0 errors, 0 warnings.
- `ruff --select S`: 37 S101 hits — 36 are pytest `assert`s in test files, 1 is the pre-existing
  `assert self._masks is not None` at `horizon_context_injector.py:68` (not in this diff). None introduced by production code.
- Import sanity (`from wired import diagnose` in deployed layout): `import ok`.
- Verdict: CLEAN.

## CODE REVIEW

- Scope: production diff is `import copy` plus the body of `from_vehicle_dna`; tests touch only the two R3 tests plus the new file. CLEAN.
- Contracts: no new field or key. `HorizonContext.threshold_mask` type unchanged (`dict[str, Any]`).
- Provenance: the 0.02 in tests cites `eras_sensitivity_masks.yaml HORIZON_MODERN.gas_lab_thresholds`.
- Boundaries: no cross-lab import (aggregator and injector are both comlab).
- Finding (WARNING, out of scope): `self._default_mask` (`__init__`, line 62) is now unread. Removing it needs `__init__`, which the task does not authorise.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-14T23:06:18Z | 2026-12-14T23:09:06Z | 2 (computed with `date -u +%s`) | ABSENT |
