# Result

## Status
completed

## Summary
Audited all 21 COMLab C4/C5/C6 slice-2 rules (`MF-006`, `MF-007`, `MF-008`, `MW-001`, `MW-003`, `MW-004`, `MW-007`, `MW-008`, `MW-009`, `MW-010`, `NS-003`, `OV-002`, `OV-003`, `SF-003`, `SF-005`, `SF-006`, `SF-007`, `SF-009`, `VL-001`, `VL-002`, `VL-003`):
- **15 REACHED** (`MF-008`, `MW-001`, `MW-003`, `MW-004`, `MW-008`, `MW-009`, `MW-010`, `NS-003`, `OV-002`, `SF-003`, `SF-005`, `SF-006`, `SF-007`, `SF-009`, `VL-003`) — each pinned by a passing regression test in `labs/comlab/registry/tests/test_t_aud_1147_reached_rules.py`.
- **6 UNREACHABLE** (`MF-006`, `MF-007`, `MW-007`, `OV-003`, `VL-001`, `VL-002`) — each documented with its stopping `file.py::function` and reason in `apps/wired/audit_tasks/surveys/T-AUD-1147_unreached_rules.md`.
- Explicitly recorded that `VL-001` shares the `LC-002` `LEAN_MIXTURE` hard gate (C6 indistinguishable) and cannot win under base, C3 (even `EF-003`-only, due to `_rank_with_evidence_tiebreak` promoting `LC-003`), C4, or C5.
- Explicitly recorded the `NS-003` freeze-frame-only RPM read at `integration_shim.py:410` (task cites `:382`): with `routing_directive={"suppress_gaslab": True}`, `INCOMPLETE_COMBUSTION`, `gas_co=0.5`, `gas_co2=6.0`, freeze-frame `engine_rpm=220.0` gives `NS-003 0.80`, live `obd_live_data.engine_rpm=220.0` only gives `__NONE__`, and freeze-frame `engine_rpm=2500.0` gives `__NONE__`.
- Recorded `MF-007` winning `0.90` in direct shim on synthetic `EGR_DILUTION_MISFIRE`, while GASLab v1 unconditionally skips `requires_dtc: true` at `labs/gaslab/gaslab/rule_engine.py:341-342`.
- No production code, rule JSON, register, or ledger was edited; no rule was retired.

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1147_unreached_rules.md` (created)
- `labs/comlab/registry/tests/test_t_aud_1147_reached_rules.py` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1147.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1147.md` (created)

## Commands executed
- Baseline checks: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` (`agy/T-AUD-1147`, `5dc40b5f`, clean).
- Preconditions check: `apps/wired/audit_tasks/codeaudit/resync_register.py` and `C:/4DApp/recheck/scratch/preauth/probe.py` present (`checked`).
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/preauth/probe.py "C:\4DApp\.agy\T-AUD-1147" healthy` (`shim: C:\4DApp\.agy\T-AUD-1147/labs\comlab\registry\integration_shim.py`).
- Static probes (via stdin, zero extra files written) against `RegistryV2Router.route_case_with_diagnostics`, `ui_payload.validate_widgets`/`build_diagnose_payload`, and `wired.composition.diagnose`.
- Quality checks on `test_t_aud_1147_reached_rules.py`: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Verification steps 1–8 with worktree `PYTHONPATH` (`labs/comlab;labs/obdlab;apps/wired;apps/ui`) and `PYTHONDONTWRITEBYTECODE=1`: `registry.__file__` confirmed inside `C:\4DApp\.agy\T-AUD-1147`.

## Validation evidence
- Step 1 (`test_t_aud_1147_reached_rules.py`): `15 passed in 0.37s`
- Step 2 (`labs/comlab`): `1639 passed, 5 skipped in 13.53s` (`git restore labs/comlab/registry/docs/case_library.html` run)
- Step 3 (`apps/wired`): `393 passed in 81.68s (0:01:21)`
- Step 4 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 128/270 passed (47.41%)`
- Step 5: `no-register-edit`
- Step 6 (`test_t_aud_654_register_sweep.py`): `49 passed in 11.95s`
- Step 7 (`git status --porcelain` before writing RESULT): only `?? apps/wired/audit_tasks/progress_notes/T-AUD-1147.md`, `?? apps/wired/audit_tasks/surveys/T-AUD-1147_unreached_rules.md`, `?? labs/comlab/registry/tests/test_t_aud_1147_reached_rules.py`
- Step 8 (`apps/ui/tests`): `196 passed in 30.51s`
- `py_compile`: exit 0; `ruff check`: `All checks passed!` (exit 0); `pyright`: `0 errors, 0 warnings, 0 informations` (exit 0); `ruff check --select S`: 2 expected pytest `S101` assert hits at lines 275–276.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–8 all match expected after-states (`15 passed`, `1639 passed, 5 skipped`, `393 passed`, `128/270`, `no-register-edit`, `49 passed`, clean write scope, `196 passed`). |
| 2 | MET (PIN only) | Survey-and-PIN audit row with no production code edits: no NEW failing cases apply; all 15 PIN cases pass on `BASE` (`5dc40b5f`) and after. |
| 3 | MET | Only the 4 paths in `### Files to touch ###` were written inside `C:\4DApp\.agy\T-AUD-1147` (no commits created per lane rule). |

## Decisions the task did not specify
- Classified `MF-007` as `UNREACHABLE` from the live app (`rule_engine.py::_matching_fault_candidates` skips `requires_dtc: true` at L341–342) while noting its direct-shim win (`0.90`) and excluding it from deletion recommendations until DTC-to-GASLab wiring is decided.
- Classified `SF-006` as `REACHED` via `route_case_with_diagnostics` (`0.70`), while noting the live-pipeline `ERR-ABORT-002` gate at `lab_pipeline_aggregator.py:351-357` when `ect_c` is below warm threshold with OBD active.
- Cited `integration_shim.py:410` (current line) alongside the task's `:382` citation for `NS-003`'s freeze-frame-only `"rpm"` mapping.
- Recorded `NS-003` score `0.80` (base `0.75` + `co2 < 8.0` SUGGESTIVE `0.05`) on `gas_co=0.5, gas_co2=6.0, ff_engine_rpm=220.0` (note: the ledger's `.85` note matches `NS-003`'s `confidence_ceiling`).
- Skipped `git branch`/`git log` paste and commits per `T-AUD-1147.go.txt` lane rules.

## Pre-existing changes preserved
None; worktree started clean at `5dc40b5f`. `labs/comlab/registry/docs/case_library.html` rewritten during the comlab test run was restored with `git restore`.

## Rollback
Remove the 4 untracked files listed in `## Files changed`.

## Remaining risks or uncertainties
- `MF-007` cannot be emitted by GASLab v1 while `requires_dtc` is skipped (`rule_engine.py:341-342`).
- `NS-003` ignores live `obd_live_data.engine_rpm` (`integration_shim.py:410`); deferred out of scope.
- `VL-003` tie-breaking against `MF-002` exhibits IEEE-754 float artifact (`0.80 + 0.05 + 0.05 = 0.9000000000000001`) when both `longft1 >= 10` and `shrtft1 >= 10`.
- `MF-006`, `MW-007`, `OV-003`, `VL-001`, and `VL-002` remain in the registry as proposed retirements (no rule retired in this row).
