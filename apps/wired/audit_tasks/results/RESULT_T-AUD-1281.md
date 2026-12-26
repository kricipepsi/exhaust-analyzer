# Result

## Status
completed

## Summary
Propagated `block_test_passed` from `apps/wired/wired/composition.py` into COMLab's `GasLabPayload` (`labs/comlab/comlab/schemas/ingestion.py`) and handled it as an open sign in `labs/comlab/registry/integration_shim.py` mirroring T-AUD-1127's `_rail_out_of_band`. A ticked block test (`block_test_passed is True`) on clean gas now prunes `FaultFamily.NO_FAULT` rules, clears `reads_healthy`, and appends `"a positive block test (combustion gases in the coolant)"` to the open signs (129-char headline, `NOT_ASSESSED`, banner `info`), while unticked inputs and HC 250 / CO2 11.8 cases remain unchanged. All 9 Verification steps passed and the 3 code registers resynced with `changed 0 gone 0`.

## Files changed
- `labs/comlab/comlab/schemas/ingestion.py` (modified, +1)
- `apps/wired/wired/composition.py` (modified, +2)
- `labs/comlab/registry/integration_shim.py` (modified, +30/-2)
- `labs/comlab/registry/tests/test_t_aud_1281_block_test_open_sign.py` (created)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_wired.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1281.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1281.md` (created)

## Commands executed
- `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` (`BASE` = `d82ebe42` / `d82ebe42287fe9c86fd16ffcfdd7fed0e07199cd`, branch `agy/T-AUD-1281`)
- Preconditions file existence checks (`checked`, no `MISSING`)
- Base `probe.py "C:/4DApp/.agy/T-AUD-1281" r1158 healthy`
- Red gate: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1281_block_test_open_sign.py` (on `BASE`: `5 failed, 7 passed in 0.59s`)
- `py_compile`, `ruff check`, `ruff check --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on all 4 `.py` files
- Verification step 1: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1281_block_test_open_sign.py`
- Verification step 2: `pytest -p no:cacheprovider -q` in `labs/comlab` + `git restore labs/comlab/registry/docs/case_library.html`
- Verification step 3: `pytest -p no:cacheprovider -q` in `apps/wired`
- Verification step 4: `v7/run_suite.py` in `apps/wired`
- Verification step 5: `resync_register.py --register <r> --base d82ebe42287fe9c86fd16ffcfdd7fed0e07199cd --apply` for `gaslab-code`, `comlab-code`, `rest-code`
- Verification step 6: `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
- Verification step 7: `git status --porcelain`
- Verification step 8: `pytest -p no:cacheprovider -q tests` in `apps/ui`
- Verification step 9: `probe.py "C:/4DApp/.agy/T-AUD-1281" r1158 healthy`
- Anti-orphan check across `ingestion.py`, `integration_shim.py`, `composition.py`

## Validation evidence
- Step 1 (after): `12 passed in 0.52s` (`registry.__file__` = `C:\4DApp\.agy\T-AUD-1281\labs\comlab\registry\__init__.py`)
- Step 1 (base): `5 failed, 7 passed in 0.59s` (all 5 `NEW` failed, all 7 `PIN` passed)
- Step 2: `1716 passed, 5 skipped in 14.12s` (`case_library.html` restored)
- Step 3: `393 passed in 82.71s (0:01:22)`
- Step 4: `Accuracy Cases: 128/270 passed (47.41%)`
- Step 5:
  - `RESYNC gaslab-code base=d82ebe42287fe9c86fd16ffcfdd7fed0e07199cd moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=d82ebe42287fe9c86fd16ffcfdd7fed0e07199cd moved 123 changed 0 gone 0 claims re-keyed 104 crosscheck rows 70`
  - `RESYNC rest-code base=d82ebe42287fe9c86fd16ffcfdd7fed0e07199cd moved 10 changed 0 gone 0 claims re-keyed 7 crosscheck rows 5`
- Step 6: `49 passed in 11.99s`
- Step 7: `git status --porcelain` lists only the files in `### Files to touch ###`
- Step 8: `210 passed in 32.30s`
- Step 9 (base):
  - `shim: C:\4DApp/.agy/T-AUD-1281/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1158a                         NF-001          0.93      banner=success | No fault found: clean combustion`
- Step 9 (after):
  - `shim: C:\4DApp/.agy/T-AUD-1281/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1158a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the car reports a positive block test (combustion ga`
  (Probe truncates `display_headline` to 110 chars; Step 1 asserts the full 129-char headline contains `"a positive block test (combustion gases in the coolant)"`.)
- Static checks: `py_compile` exit 0; `ruff check` exit 0 (`All checks passed!`); `ruff check --select S` exit 0 on the 3 production files (26 `S101` assert warnings on the pytest file only); `pyright` 0 errors on changed lines (8 pre-existing errors elsewhere: 7 in `composition.py` lines 298, 434, 813, 815, 817, 821, 823 and 1 in `integration_shim.py` line 1416).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1-9 all printed expected after-states (see Validation evidence). |
| 2 | MET | `test_t_aud_1281_block_test_open_sign.py` printed `5 failed, 7 passed in 0.59s` on `BASE` (all 5 `NEW` failed, all 7 `PIN` passed) and `12 passed in 0.52s` after. |
| 3 | MET | `git status --porcelain` contains only paths listed in `### Files to touch ###` (no commits made per dispatch override; Cowork commits on promote). |

## Decisions the task did not specify
- Represented `PART` and `FULL` decode payloads using `vin_confidence="PARTIAL"` and `vin_confidence="HIGH"` (the valid `VinConfidence` enum values) across both `RegistryV2Router.route_case_with_diagnostics` and `LabPipelineAggregator().process`.
- Named the new prune gating key `_GATING_KEY_BLOCK_TEST = "block_test_passed:true"` with `_PRUNE_REASON_FAMILY_GATE`, mirroring `_GATING_KEY_NO_CATALYST = "has_catalyst:false"` and `_GATING_KEY_VPWR = "control_module_voltage_v:out_of_band"`.
- In the `PIN` case for HC 250, CO2 11.8 (`COOLANT_LEAK_INTERNAL`), pinned both `gas_o2=0.2` (`MW-003`, `0.90`) and `gas_o2=3.0` (`MF-001`, `0.951`).

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
No commits were made in this worktree (per dispatch override). Revert tracked edits with `git restore` on the 9 modified paths and remove the 3 created files (`test_t_aud_1281_block_test_open_sign.py`, `progress_notes/T-AUD-1281.md`, `results/RESULT_T-AUD-1281.md`).

## Remaining risks or uncertainties
- None for T-AUD-1281. T-AUD-1159 remains out of scope (coolant finding beside a ranked misfire verdict).
- Note: git branch/log paste skipped per dispatch override (branch is `agy/T-AUD-1281`; Cowork commits and promotes).
