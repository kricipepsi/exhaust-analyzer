# Result

## Status
completed

## Summary
Flipped the `enable_fatal_gates` default from `False` to `True` in `apps/wired/wired/composition.py::diagnose` and `labs/comlab/comlab/core/lab_pipeline_aggregator.py::LabPipelineAggregator.__init__` (updating the two default-off comments while leaving `enable_delta_v2` and `enable_vpwr_gate` at `False`), added the three R2 tests in `apps/wired/tests/test_t_aud_885_default_fatal_gates.py` (verified red on `BASE`), and applied all four R3 test re-pins (recorded as soft `SCOPE` findings in `T-AUD-885.blocker.json`). All Verification steps 1–6 pass.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-18T21:24:42Z | 2026-12-18T21:29:11Z | 4.5 | ABSENT |

## Files changed
- `apps/wired/wired/composition.py` (modified: R1 default `True` and docstring sentence)
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py` (modified: R1 default `True` and `WHY:` comment)
- `apps/wired/tests/test_t_aud_885_default_fatal_gates.py` (created: R2 tests a–c)
- `labs/comlab/tests/unit/test_fatal_gate_wiring.py` (modified: R3 re-pin in `test_fatal_gates_inert_when_off`)
- `labs/comlab/tests/unit/test_t_coma_17_gas_sample_reasons.py` (modified: R3 re-pin in `test_invalid_sample_is_scored_at_low_certainty_with_reason`)
- `apps/wired/tests/test_tunable_reweight.py` (modified: R3 re-pin on two `diagnose(raw_inputs)` calls)
- `apps/wired/tests/test_fatal_gate.py` (modified: R3 rename/re-pin to `test_default_on_verdict_unchanged`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-885.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-885.blocker.json` (created: 4 soft `SCOPE` findings per R3, validated `OK`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-885.md` (created)

## Commands executed
- First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `PYTHONPATH` import check, precondition file existence check.
- Baseline Verification steps 1–6 on `BASE` (`5c74edd1`).
- Red-gate pytest run on `BASE`: `pytest -p no:cacheprovider -v --tb=short tests/test_t_aud_885_default_fatal_gates.py`.
- Linters & static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Blocker record validation: `validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-885.blocker.json`.
- Final Verification steps 1–6 (with `PYTHONPATH="$PWD\labs\comlab;$PWD\apps\wired"` and `PYTHONDONTWRITEBYTECODE=1`).

## Validation evidence
- Step 1 (`D2.py | cut -c1-9`): `REPRO D2 ` (base) -> `NOREPRO D` (after).
- Step 2 (`enable_fatal_gates: bool = False` grep counts): `composition.py:1`, `lab_pipeline_aggregator.py:1` (base) -> `composition.py:0`, `lab_pipeline_aggregator.py:0` (after).
- Step 3 (`labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`): `1326 passed, 5 skipped in 9.95s` (base) -> `1326 passed, 5 skipped in 10.07s` (after).
- Step 4 (`apps/wired` pytest): `322 passed in 40.37s` (base) -> `325 passed in 38.96s` (after; +3 new tests).
- Step 5 (`apps/ui` pytest): `171 passed in 22.78s` (base) -> `171 passed in 25.24s` (after).
- Step 6 (`git status --porcelain`): only the authorised write scope (uncommitted per `T-AUD-885.go.txt` lane rules).
- Red gate on `BASE`: `2 failed, 1 passed in 1.02s` — (a) `AssertionError: assert 'GAS_DOMINANT' == 'FATAL_INCOMPLETE'`, (b) `PASSED`, (c) `AssertionError: assert False is True`.
- `validate_blocker_record.py`: `OK apps\wired\audit_tasks\progress_notes\T-AUD-885.blocker.json (1 record(s), 0 failing)`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1–6 all print the exact expected after-states (`NOREPRO D`, `:0`/`:0`, `1326 passed, 5 skipped`, `325 passed`, `171 passed`, authorised paths only). |
| 2 | MET | On `BASE` (`5c74edd1`), `test_diagnose_invalid_sample_aborts_by_default` failed with `AssertionError: assert 'GAS_DOMINANT' == 'FATAL_INCOMPLETE'`, `test_diagnose_normal_case_not_fatal_by_default` passed, and `test_aggregator_enable_fatal_gates_defaults_true` failed with `AssertionError: assert False is True`. |
| 3 | MET | `git status --porcelain` contains only paths listed in `### Files to touch ###` plus `T-AUD-885.blocker.json` (authorised by header). No `git commit` run per `T-AUD-885.go.txt` lane rules. |

## Decisions the task did not specify
- Per `T-AUD-885.go.txt` lane rules, did not run `git commit`, `git push`, `git switch`, or `git checkout`, used `git restore` for `case_library.html`, and omitted the git branch/log paste here; Cowork promotes the worktree changes onto `audit-T-AUD-fixes-20261211`.

## Pre-existing changes preserved
None (worktree started clean at `5c74edd1`).

## Rollback
In this worktree, `git restore` the 6 modified files and remove the 4 created files (`test_t_aud_885_default_fatal_gates.py`, `T-AUD-885.md`, `T-AUD-885.blocker.json`, `RESULT_T-AUD-885.md`).

## Remaining risks or uncertainties
None. The v7 corpus cases that fail the sample gate (including `CSV-095`) are tracked out-of-scope under T-AUD-1018.
