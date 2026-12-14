# Result

## Status
completed

## Summary
`HorizonContextInjector.from_vehicle_dna()` now returns `copy.deepcopy(masks["horizons"][<horizon>])` for every
horizon, MODERN included. It reads the same `_load_masks()` entry as `LabPipelineAggregator`, and a caller that mutates
the returned mask no longer changes the cache (T-AUD-671 D12). Probe D12: REPRO -> NOREPRO.

## Files changed
Commit 1 `f67fe314` on `audit-T-AUD-fixes-20261211`:
- `labs/comlab/comlab/core/horizon_context_injector.py`: `import copy`; `from_vehicle_dna` body (MODERN special case removed, deep copy).
- `labs/comlab/tests/unit/test_t_aud_671_d12_injector_copy.py`: NEW (R2 tests a, b).
- `labs/comlab/tests/unit/test_horizon_context_injector.py`: R3 renames/re-pins of two tests only.
Commit 2: `apps/wired/audit_tasks/progress_notes/T-AUD-825.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-825.md`.

## Commands executed
- First action, Preconditions, Verification 1-3 on BASE and after (output in the note).
- `pytest -q tests/unit/test_t_aud_671_d12_injector_copy.py` on BASE code (red), after (green), and with the shared-object mutant (red).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 .py files.
- Deployed-layout import sanity: `from wired import diagnose` -> `import ok`.

## Validation evidence
- Step 1: base `REPRO D12 aliased=True, modern_mask_empty=True, aggregator_modern_lambda_tol=0.02 ...`; after `NOREPRO D12 aliased=False, modern_mask_empty=False`.
- Step 2: base `1159 passed, 5 skipped`; after `1161 passed, 5 skipped` (+2 NEW tests; no failed, no error).
- Step 3: after commit 1, no line for this row's code/test files; remaining lines belong to parallel rows (see below).
- ruff: All checks passed. pyright: 0 errors. S101 only on test asserts and the pre-existing line-68 assert.
- Previous decisive failure absent: `aliased=False` and the MODERN mask is non-empty with `lambda_tolerance` 0.02.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1-3 after-state above |
| 2 | MET | On BASE: (a) `AssertionError: assert '__mutation__' not in {...}` (shared object); (b) `KeyError: 'gas_lab_thresholds'` (empty MODERN mask). Mutant without deepcopy: (a) fails. |
| 3 | MET (for this row) | `git show --stat f67fe314` lists only the 3 Files-to-touch paths. `git diff 6f390eab --stat` also lists `PROGRESS.md` (Cowork's ledger commit `d7f02e3b`) and T-AUD-814 files (commit `e99e51d4`), committed by other sessions on the shared branch after BASE. |

## Decisions the task did not specify
- R3(a) renamed test uses the conftest `era_masks_path` fixture (live YAML), because the module's temp YAML has no `gas_lab_thresholds` and the ruling asserts lambda tolerance 0.02. The aggregator mask is read via `LabPipelineAggregator(masks_yaml_path=era_masks_path)._injector._load_masks()`.
- `import copy` added at module top (needed by R1's `copy.deepcopy`; outside the method body).
- NEW test (a) checks all three horizons and also mutates a nested key (`gas_lab_thresholds.lambda_tolerance`), so a shallow copy would also fail.
- `self._default_mask` in `__init__` is now unread; left in place because Files to touch limits the edit to `from_vehicle_dna`.

## Pre-existing changes preserved
Parallel-row files untouched and unstaged: `apps/wired/tests/test_t_coma_1_non_starter_family_gate.py`,
`apps/wired/tests/test_t_coma_6_firing_predicate.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-814.md`, and the
T-AUD-814/775 files (since committed by that row as `e99e51d4`).

## Rollback
`git -C C:/4DApp/repo revert <commit 2> f67fe314` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Dead attribute `HorizonContextInjector._default_mask` (out of scope; Cowork may schedule removal).
- The T-FX-PURGE-1 "MODERN uses default lab settings" note in `eras_sensitivity_masks.yaml` comments now disagrees with the injector (out of scope; the aggregator already read the MODERN mask).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 6f390eab..HEAD   (before commit 2)
e99e51d4 fix(T-AUD-814): EF-004 P0606 row GATING so EF-004 needs P0606 (T-AUD-775 D2)
f67fe314 fix(T-AUD-825): injector returns a deep copy of the aggregator's horizon mask (T-AUD-671 D12)
d7f02e3b ledger: T-AUD-821 accepted (score 5, tier 1 Cowork review; probe NOREPRO, comlab 1159 passed)
```
Commit 2 (note + this RESULT) follows on the same branch. This row's commits: `f67fe314` and commit 2.
