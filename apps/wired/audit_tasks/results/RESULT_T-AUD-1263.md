# Result

## Status
completed

## Summary
High-idle (2500 rpm) gas readings above NF-001's `hc` or `co` limit, or outside its `obd_lambda` window, now withhold `NF-001` via `_health_contradicted` and name the offending 2500 rpm sample via `_open_signs` (numbers formatted with `_count_text`, headlines fitted to 140 chars via `_fit_text`). All three limits are read from the loaded NF-001 rule's `obd_evidence` rows via the single pure helper `_nf001_high_idle_limits` with zero new numeric literals. Because `high_idle_co` and `high_idle_lambda` were dropped from `_PID_DISPATCH` by T-AUD-672 D13 (pinned absent by `test_t_aud_672_d13.py` and `test_shim_high_idle_pids.py:28`), they are resolved directly from `gas_lab_output` into dedicated `_Observation` fields (withheld when `sample_validity == "INVALID"`), recorded as a soft `STALE-ANCHOR` in `T-AUD-1263.blocker.json`.

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: `_Observation`, `_build_observation`, `_nf001_high_idle_limits`, `_high_idle_signs`, `_health_contradicted`, `_open_signs`, `_reads_healthy`, `_score_rule`, `RegistryV2Router.route_case_with_diagnostics`)
- `labs/comlab/registry/tests/test_t_aud_1263_bad_2500_sample.py` (created: 5 NEW + 4 PIN tests)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1263.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1263.blocker.json` (created; validated `OK`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1263.md` (created)

## Commands executed
- Baseline git check & preconditions (worktree `C:\4DApp\.agy\T-AUD-1263`, branch `agy/T-AUD-1263`, base `f279a45f`).
- `probe.py` on base and after (passing worktree root).
- `validate_blocker_record.py` on `T-AUD-1263.blocker.json`.
- Red gate: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1263_bad_2500_sample.py` on base.
- `py_compile`, `ruff check`, `ruff check --select S`, `pyright` on touched `.py` files.
- Full Verification steps 1–9 (no git commit/push/switch per worktree lane rules).

## Validation evidence
- Blocker validator: `OK apps\wired\audit_tasks\progress_notes\T-AUD-1263.blocker.json` (`1 record(s), 0 failing`).
- Step 1 (`registry/tests/test_t_aud_1263_bad_2500_sample.py`):
  - BASE: `5 failed, 4 passed in 0.48s` (all 5 NEW failed on `assert 'NF-001' != 'NF-001'`; all 4 PIN passed).
  - After: `9 passed in 0.53s`.
- Step 2 (`labs/comlab`): `1725 passed, 5 skipped in 14.08s`; `labs/comlab/registry/docs/case_library.html` restored.
- Step 3 (`apps/wired`): `393 passed in 86.59s (0:01:26)`.
- Step 4 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 128/270 passed (47.41%)`.
- Step 5 (`resync_register.py --base f279a45fb8e23b0a7c4b78fa994d424066527fa1 --apply`):
  - `RESYNC gaslab-code base=f279a45fb8e23b0a7c4b78fa994d424066527fa1 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=f279a45fb8e23b0a7c4b78fa994d424066527fa1 moved 69 changed 0 gone 0 claims re-keyed 58 crosscheck rows 41`
  - `RESYNC rest-code base=f279a45fb8e23b0a7c4b78fa994d424066527fa1 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- Step 6 (`test_t_aud_654_register_sweep.py`): `49 passed in 14.17s`.
- Step 7 (`git status --porcelain`): only authorised files (before creating `RESULT_T-AUD-1263.md`).
- Step 8 (`apps/ui/tests`): `210 passed in 34.13s`.
- Step 9 (`probe.py` after):
  - `shim: C:\4DApp\.agy\T-AUD-1263/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1263a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm sample of HC 200 ppm`
  - `r1263b                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm lambda of 1.1017`
  - `r1263c                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm sample of CO 0.8 %`
  - `r1139a                         FORM REFUSES ['High-idle NOx (ppm) is required once any 2500 rpm gas value is entered.']`
  - `r1139b                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm sample of HC 900 ppm, a 2`
- Full headlines (all <= 140 chars):
  - `r1263a: len=105 | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm sample of HC 200 ppm`
  - `r1263b: len=101 | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm lambda of 1.1017`
  - `r1263c: len=103 | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm sample of CO 0.8 %`
  - `r1139b: len=135 | The readings match no known fault or healthy pattern, but the car reports a 2500 rpm sample of HC 900 ppm, a 2500 rpm lambda of 1.19904`
- `ruff check` & `ruff check --select S`: `All checks passed!`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–9 all match expected after-states (see Validation evidence). |
| 2 | MET | `test_t_aud_1263_bad_2500_sample.py`: `5 failed, 4 passed` on BASE (all NEW failed on intended `NF-001` assertion; all PIN passed); `9 passed` after. |
| 3 | MET | Only files in `### Files to touch ###` plus dispatch-header-authorised `T-AUD-1263.blocker.json` were modified/created. No commit made per worktree lane rules (Cowork commits on promote). |

## Decisions the task did not specify
- `high_idle_co` and `high_idle_lambda` are absent from `_PID_DISPATCH` (pinned by `test_t_aud_672_d13.py` and `test_shim_high_idle_pids.py:28`), contradicting R1's premise. Resolved by reading both directly from `gas_lab_output` onto `_Observation` (withheld on `sample_validity == "INVALID"`) and logging a soft `STALE-ANCHOR` in `T-AUD-1263.blocker.json`.
- `_nf001_high_idle_limits` finds NF-001 via `r.fault_family is FaultFamily.NO_FAULT` (unique in `no_fault.json`) to satisfy `test_t_aud_1116_shim_conditions_named.py` AST check without modifying `no_fault.json`.
- `_score_rule(rule, obs)` keeps its 2-arg signature and `RegistryV2Router.__init__` adds no attribute, preserving compatibility with unit tests that use `RegistryV2Router.__new__` and monkeypatch `_score_rule` with a 2-arg lambda.
- `_health_contradicted`, `_open_signs`, and `_reads_healthy` accept optional `high_idle_limits` defaulting to `(None, None, None, None)` so existing 1-arg callers stay untouched.

## Pre-existing changes preserved
None; worktree started clean at `f279a45f`. Pre-existing pyright error at `labs/comlab/registry/integration_shim.py:1484` (`c2_stft_idle + c2_ltft_idle`, `float | None`) left untouched.

## Rollback
`git restore labs/comlab/registry/integration_shim.py apps/wired/audit_tasks/codeaudit/candidates_comlab.csv apps/wired/audit_tasks/codeaudit/claims_comlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and remove the untracked `test_t_aud_1263_bad_2500_sample.py`, `T-AUD-1263.md`, `T-AUD-1263.blocker.json`, and `RESULT_T-AUD-1263.md`.

## Remaining risks or uncertainties
- Soft finding recorded in `T-AUD-1263.blocker.json` awaits Cowork confirmation (keep `high_idle_co` and `high_idle_lambda` out of `_PID_DISPATCH` per T-AUD-672 D13).
- `git branch` / `git log` commit paste skipped per worktree lane instructions (no commit made; Cowork promotes from `agy/T-AUD-1263`).
