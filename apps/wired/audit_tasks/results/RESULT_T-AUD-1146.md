# Result

## Status
completed

## Summary
Audited all 20 slice-1 unreached COMLab v2 registry rules (`CF-005`, `CF-006`, `CF-007`, `CS-001`, `CS-002`, `CT-001`, `CT-002`, `CT-003`, `CT-005`, `CT-006`, `CT-009`, `CT-010`, `CT-011`, `EF-005`, `EL-003`, `IF-001`, `II-001`, `II-002`, `LC-004`, `MF-005`) at `BASE` `5dc40b5f`.
- **13 `REACHED`** via `RegistryV2Router().route_case_with_diagnostics`: `CF-005`, `CS-001`, `CT-001`, `CT-002`, `CT-005`, `CT-006`, `CT-009`, `CT-010`, `CT-011`, `IF-001`, `II-001`, `II-002`, `LC-004`. (Of these, 6 also win end-to-end through the real form `ui_payload.build_diagnose_payload` -> `wired.composition.diagnose`: `CS-001`, `CT-005`, `CT-006`, `CT-009`, `CT-010`, `II-001`; the other 7 carry explicit form/GASLab/Stage A caveats in the survey report.)
- **7 `UNREACHABLE`**: `CF-006`, `CF-007`, `CS-002`, `CT-003`, `EL-003`, `MF-005` (`integration_shim.py::_apply_competition`), and `EF-005` (`lab_pipeline_aggregator.py::LabPipelineAggregator.run_fatal_gates_and_routing`, Stage A `ERR-ABORT-001`).
- No rule was retired; candidate follow-ups are listed under `Proposed retirements` in the survey report.
- Added 13 PIN regression tests in `labs/comlab/registry/tests/test_t_aud_1146_reached_rules.py`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| survey + implement + verify | 2026-12-25T22:21:51Z | 2026-12-25T22:27:57Z | 6.1 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1146_unreached_rules.md` (created)
- `labs/comlab/registry/tests/test_t_aud_1146_reached_rules.py` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1146.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1146.md` (created)

## Commands executed
- First action / preconditions: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` (`agy/T-AUD-1146`, `5dc40b5f`, `checked`).
- Rule inspection + probes: Python scripts inspecting `labs/comlab/registry/rules/*.json`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/comlab/core/lab_pipeline_aggregator.py`, `labs/gaslab/gaslab/{rule_engine.py,resolution.py,validity_gates.py,data/gas_lab_ontology.yaml}`, running `RegistryV2Router().route_case_with_diagnostics` and the `probe.py` form pattern (`ui_payload.validate_widgets` + `ui_payload.build_diagnose_payload` + `wired.composition.diagnose`).
- Lint on new test file: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`.
- Verification steps 1–8 with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH` set to this worktree's `labs/comlab;labs/obdlab;apps/wired;apps/ui` (confirmed `registry.__file__` and `integration_shim.__file__` resolved inside `C:\4DApp\.agy\T-AUD-1146`).
- `git restore labs/comlab/registry/docs/case_library.html` after step 2.

## Validation evidence
- Step 1 (`registry/tests/test_t_aud_1146_reached_rules.py`): `13 passed in 0.45s`
- Step 2 (`labs/comlab`): `1637 passed, 5 skipped in 13.38s` (`case_library.html` restored)
- Step 3 (`apps/wired`): `393 passed in 81.75s (0:01:21)`
- Step 4 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 128/270 passed (47.41%)`
- Step 5 (register edit check): `no-register-edit`
- Step 6 (`apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`): `49 passed in 12.16s`
- Step 7 (`git status --porcelain`): only `apps/wired/audit_tasks/progress_notes/T-AUD-1146.md`, `apps/wired/audit_tasks/surveys/T-AUD-1146_unreached_rules.md`, `labs/comlab/registry/tests/test_t_aud_1146_reached_rules.py` before writing this RESULT file
- Step 8 (`apps/ui` `tests`): `196 passed in 29.56s`

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | Steps 1–8 above (P1: 20 rule lines in report; P2: `13 passed`; P3: `1637 passed, 5 skipped`; P4: `393 passed`; P5: `128/270`; P6: `49 passed`; P7: `196 passed`) |
| 2 | NEW cases fail on BASE and PIN cases pass on both | MET | 0 NEW cases (no production edit / `echo no-register-edit`); 13 PIN cases pass on `BASE` (`13 passed in 0.45s`) |
| 3 | Only paths in `### Files to touch ###` touched | MET | `git status --porcelain` shows only the 4 authorized files (no commits made per lane note `.go.txt`) |

## Decisions the task did not specify
- Classified `REACHED` at the `route_case_with_diagnostics` boundary (so `test_t_aud_1146_reached_rules.py` stays inside `labs/comlab/registry/tests/` with no cross-lab import into `apps/ui` or `apps/wired`), while documenting the exact end-to-end form caveats for `CF-005`, `CT-001`, `CT-002`, `CT-011`, `IF-001`, `II-002`, and `LC-004`.
- Classified `EF-005` as `UNREACHABLE` per R1's explicit instruction ("EF-005: SAMPLE_INVALID aborts at Stage A, so show the gate"), citing `lab_pipeline_aggregator.py::LabPipelineAggregator.run_fatal_gates_and_routing` (and noting its router-level tie/dominance behavior as well).
- Kept `test_t_aud_1146_reached_rules.py` as 13 PIN cases (0 NEW cases) since no rule or production file is modified in this row.

## Pre-existing changes preserved
None; starting `git status --porcelain` was clean.

## Rollback
Remove the 4 untracked files created by this row: `apps/wired/audit_tasks/surveys/T-AUD-1146_unreached_rules.md`, `labs/comlab/registry/tests/test_t_aud_1146_reached_rules.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1146.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1146.md`.

## Remaining risks or uncertainties
- Follow-up rows are needed to decide whether to retire or re-precedence the 7 `UNREACHABLE` rules (`CF-006`, `CF-007`, `CS-002`, `CT-003`, `EF-005`, `EL-003`, `MF-005`) and whether to address the 7 form-blocked router-REACHED rules (`CF-005`, `CT-001`, `CT-002`, `CT-011`, `IF-001`, `II-002`, `LC-004`).
- `git branch` / `git log` paste omitted per lane note `.go.txt` (Cowork promotes/commits from `agy/T-AUD-1146`).
