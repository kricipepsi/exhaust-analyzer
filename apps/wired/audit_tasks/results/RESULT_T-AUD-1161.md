# Result

## Status
completed

## Summary
Implemented T-AUD-1161 in `labs/gaslab/gaslab/rule_engine.py`: removed the `lean_states` bypass from `_separate_o2_bias_high_by_trim` and the `rich not in candidates` bypass from `_separate_o2_bias_low_by_trim` so that without fuel-trim evidence (`fuel_trim is None`) neither `O2_SENSOR_BIASED_HIGH` nor `O2_SENSOR_BIASED_LOW` can win, and updated both docstrings to state "without trim evidence the sensor state never wins".
Added matching trim-gated `O2_SENSOR_BIASED_HIGH` reachability probes (`fuel_trim=-10.0`, G3 reading, NARROWBAND DNA) in `test_rule_engine_reachability.py` and `test_validators.py`.
Added `labs/gaslab/tests/unit/test_t_aud_1161_o2_bias_needs_trim.py`, verified red on `BASE` `a52aca31` (`1 failed, 3 passed`) and green after (`4 passed`).
All four suites passed with P2/P3 counts, v7 held at `128/270` (P4), `resync_register.py` updated `gaslab-code` with `gone 0`, and the register sweep passed `49 passed` (P5).

## Files changed
- `labs/gaslab/gaslab/rule_engine.py` (MODIFY: R1)
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py` (MODIFY: R2 probe)
- `labs/gaslab/tests/unit/test_validators.py` (MODIFY: R2 probe)
- `labs/gaslab/tests/unit/test_t_aud_1161_o2_bias_needs_trim.py` (CREATE: R-test)
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (MODIFY: step 7 resync)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (MODIFY: step 7 resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFY: step 7 resync)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1161.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1161.md` (CREATE)

## Commands executed
- First action and preconditions (PowerShell): `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1161`), `git rev-parse --short HEAD` (`a52aca31`), `git rev-parse HEAD` (`a52aca31e210380b922d9b4ae0f9356f1d52c70d`), `Test-Path` on the four precondition files.
- Import check with worktree `PYTHONPATH` (`labs/gaslab;labs/comlab;labs/obdlab;apps/wired;apps/ui`): confirmed `gaslab`, `comlab`, `obdlab`, `wired` all resolve under `C:\4DApp\.agy\T-AUD-1161`.
- Verification step 1 on `BASE` (PowerShell, `PYTHONDONTWRITEBYTECODE=1`, `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_1161_o2_bias_needs_trim.py` from `labs/gaslab`).
- Verification steps 1–9 (PowerShell equivalents with worktree `PYTHONPATH`, `PYTHONDONTWRITEBYTECODE=1`, and `PYTHONIOENCODING=utf-8` for step 7).

## Validation evidence
- Step 1 (on `BASE` `a52aca31`): `1 failed, 3 passed in 0.48s` (`test_p1_no_trim_is_not_o2_sensor_biased_high` failed returning `O2_SENSOR_BIASED_HIGH`; 3 PIN cases passed).
- Step 1 (after): `4 passed in 0.41s`
- Step 2 (`labs/gaslab`): `730 passed, 1 skipped, 5 deselected in 36.63s`
- Step 3 (`apps/wired`): `393 passed in 84.77s (0:01:24)`
- Step 4 (`labs/comlab` + `git restore labs/comlab/registry/docs/case_library.html`): `1725 passed, 5 skipped in 14.48s`
- Step 5 (`apps/ui` `tests`): `210 passed in 33.50s`
- Step 6 (`apps/wired` `v7/run_suite.py`): `Accuracy Cases: 128/270 passed (47.41%)` (exit code 1 from pre-existing failing v7 cases)
- Step 7 (`resync_register.py --register gaslab-code --base a52aca31e210380b922d9b4ae0f9356f1d52c70d --apply`): `RESYNC gaslab-code base=a52aca31e210380b922d9b4ae0f9356f1d52c70d moved 5 changed 0 gone 0 claims re-keyed 5 crosscheck rows 5`
- Step 8 (`test_t_aud_654_register_sweep.py`): `49 passed in 9.90s`
- Step 9 (`git status --porcelain`):
  - ` M apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv`
  - ` M apps/wired/audit_tasks/codeaudit/claims_gaslab.csv`
  - ` M apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv`
  - ` M labs/gaslab/gaslab/rule_engine.py`
  - ` M labs/gaslab/tests/unit/test_rule_engine_reachability.py`
  - ` M labs/gaslab/tests/unit/test_validators.py`
  - `?? apps/wired/audit_tasks/progress_notes/T-AUD-1161.md`
  - `?? labs/gaslab/tests/unit/test_t_aud_1161_o2_bias_needs_trim.py`
  - (plus `?? apps/wired/audit_tasks/results/RESULT_T-AUD-1161.md`, created in this step)

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Step 1: the NEW case fails on `BASE` and passes after; the PIN cases pass on both (P1) | MET | `1 failed, 3 passed in 0.48s` on `BASE` `a52aca31`; `4 passed in 0.41s` after. |
| 2 | Steps 2-6: P2, P3, P4 | MET | gaslab `730 passed, 1 skipped, 5 deselected`; wired `393 passed`; comlab `1725 passed, 5 skipped`; ui `210 passed`; v7 `Accuracy Cases: 128/270 passed (47.41%)`. |
| 3 | Steps 7, 8: one `RESYNC` line with `gone 0`; P5 | MET | `RESYNC gaslab-code base=a52aca31e210380b922d9b4ae0f9356f1d52c70d moved 5 changed 0 gone 0 claims re-keyed 5 crosscheck rows 5`; `49 passed in 9.90s`. |
| 4 | This row's changes touch only paths named in `### Files to touch ###` | MET | Step 9 `git status --porcelain` shows only the 9 paths listed in `### Files to touch ###` (including this RESULT). |

## Decisions the task did not specify
1. Followed `T-AUD-1161.go.txt` overrides: stayed on `agy/T-AUD-1161` at `a52aca31`, ran no `git commit`/`push`/`switch`/`checkout`, skipped the git branch/log paste, ran plain PowerShell instead of Git Bash, and set `PYTHONPATH` to this worktree's package directories.
2. In R1 docstrings, updated the parenthetical task references to `(T-AUD-979, T-AUD-1161)` and `(T-AUD-975, T-AUD-1161)` alongside the required phrase "without trim evidence the sensor state never wins".
3. Restored `labs/comlab/registry/docs/case_library.html` with `git restore` inside Verification step 4 as mandated by the task.

## Pre-existing changes preserved
Worktree started clean on `agy/T-AUD-1161` at `a52aca31`. No pre-existing modifications existed.

## Rollback
Restore modified files with `git restore labs/gaslab/gaslab/rule_engine.py labs/gaslab/tests/unit/test_rule_engine_reachability.py labs/gaslab/tests/unit/test_validators.py apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv apps/wired/audit_tasks/codeaudit/claims_gaslab.csv apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` and remove the three created untracked files (`test_t_aud_1161_o2_bias_needs_trim.py`, `T-AUD-1161.md`, `RESULT_T-AUD-1161.md`).

## Remaining risks or uncertainties
- `test_t_aud_1161_o2_bias_needs_trim.py` asserts `!= O2_SENSOR_BIASED_HIGH` / `!= O2_SENSOR_BIASED_LOW` for the `fuel_trim=None` cases (matching R-test); the next row (`T-AUD-1162`) covers trims entered in the live STFT/LTFT fields rather than the idle pair.
- Git branch/log paste skipped per `T-AUD-1161.go.txt`; Cowork commits and promotes into `audit-T-AUD-fixes-20261211`.
