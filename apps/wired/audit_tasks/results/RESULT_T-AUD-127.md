# Result

## Status
completed

## Summary
Replaced VINLab's unsourced euro/induction `stress_idle_rpm` table with the per-vehicle `noise_rpm` (U.2) -> UNECE R51 from `rated_rpm` -> `STRESS_DEFAULT = 3750` chain bounded to `[2800, 5000]`, updated `VinDNA.stress_idle_rpm_target` default from `3000` to `3750`, updated unit tests and pre-refactor fixtures per R1-R5, and verified all four mutants M1-M4.

phase | start (UTC) | end (UTC) | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-07T14:43:26Z | 2026-12-07T14:54:00Z | 10.6 | ABSENT

## Files changed
- `labs/vinlab/vinlab/overlay/stress_rpm.py` (modified — R1)
- `labs/vinlab/vinlab/decoder.py` (modified — R2)
- `labs/vinlab/vinlab/models.py` (modified — R5)
- `labs/vinlab/tests/conftest.py` (modified — R3)
- `labs/vinlab/tests/unit/test_stress_rpm.py` (modified — R3)
- `labs/vinlab/tests/unit/test_euro_unknown_horizon.py` (modified — R4)
- `labs/vinlab/tests/unit/test_decode_isolation.py` (modified — R4)
- `labs/vinlab/tests/unit/test_models.py` (modified — R5)
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1357K0F17697151.json` (modified — R4)
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1BB0FCF23935016.json` (modified — R4)
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/VF1CB05CF25935016.json` (modified — R4)
- `labs/vinlab/tests/fixtures/vindna_pre_refactor/WBA4W9C5ZLYYYYYYY.json` (modified — R4)
- `apps/wired/audit_tasks/progress_notes/T-AUD-127.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-127.md` (created)
- `C:/4DApp/recheck/T-AUD-127/after.json` (created — Verification step 4 run-time output)

## Commands executed
- First action & preconditions: `git branch --show-current`, `git status --porcelain`, `Select-String ... test_stress_rpm.py`, precondition file check (`checked`).
- Baseline step 1 (before edits): `pytest -p no:cacheprovider -q` in `labs/vinlab` -> `403 passed, 8 skipped in 10.01s`.
- Red gate (after R3/R4/R5 test edits, before R1/R2/R5 production edits): scoped pytest -> `18 failed, 24 passed in 3.59s`.
- Mutants M1-M4 (each tested and reverted by hand).
- Static checks: `py_compile`, `ruff check --no-cache --select S` (production files: `All checks passed!`), `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (`0 errors, 0 warnings, 0 informations`).
- Final Verification steps 1-4 (after all edits and mutant reverts) + `git status --porcelain`.

## Validation evidence
- Previous decisive failure (red gate): `18 failed, 24 passed in 3.59s` (`TypeError: stress_idle_rpm() got an unexpected keyword argument 'noise_rpm'` in `test_stress_rpm.py`, plus `AssertionError` for `3750`/U.2/R51 targets in `test_euro_unknown_horizon.py`, `test_decode_isolation.py`, and `test_models.py`).
- Verification step 1: `404 passed, 8 skipped in 10.43s` (matches P1 after).
- Verification step 2: `27 passed in 0.49s` (`labs/dnalab`), `193 passed in 10.72s` (`apps/wired/tests`), `80 passed in 7.70s` (`apps/ui`) (matches P2).
- Verification step 3: `All checks passed!` (`ruff check --no-cache` on 8 `.py` files) and `0` (`grep -c -e make_stress_profile -e Horizon labs/vinlab/vinlab/overlay/stress_rpm.py`).
- Verification step 4: `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` (matches P3).
- Mutants M1-M4:
  - M1 (delete `STRESS_MIN <=`): `test_u2_below_band_falls_back_to_r51_from_rated_rpm` failed (`assert 2500 == 3750`; `1 failed, 5 passed`).
  - M2 (`0.75` -> `0.5`): `test_r51_low_rated_speed_uses_three_quarters` failed (`assert 3750 == 3000`; `1 failed, 5 passed`).
  - M3 (`STRESS_DEFAULT = 3500`): `test_missing_both_returns_default` & `test_r51_below_band_falls_back_to_default` failed (`assert 3500 == 3750`; `2 failed, 4 passed`).
  - M4 (R2 `noise_rpm=None`): `test_stress_target_takes_vref_noise_rpm` failed (`assert 3750 == 4500`; `1 failed, 16 passed`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints `404 passed, 8 skipped in 10.43s` (P1 after, including 6 new R3 tests, 2 new R4 decode tests, and R4/R5 pinned assertions). |
| 2 | MET | Verification step 2 prints `27 passed in 0.49s` (`labs/dnalab`), `193 passed in 10.72s` (`apps/wired/tests`), `80 passed in 7.70s` (`apps/ui`), with no `failed` or `error` word. |
| 3 | MET | Verification step 3 prints `All checks passed!` and `0`. |
| 4 | MET | Verification step 4 prints `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, and `gained 0 lost 0`. |
| 5 | MET | Mutants M1-M4 each failed their named target test and were reverted cleanly, recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-127.md`. |

## Decisions the task did not specify
- Named the 6 new tests in `labs/vinlab/tests/unit/test_stress_rpm.py` descriptively (`test_u2_noise_rpm_in_band_wins`, `test_u2_below_band_falls_back_to_r51_from_rated_rpm`, `test_r51_low_rated_speed_uses_three_quarters`, `test_r51_high_rated_speed_uses_half`, `test_r51_below_band_falls_back_to_default`, `test_missing_both_returns_default`) matching the 6 input/output pairs in R3.
- Deleted `from vinlab.models import Horizon` from `labs/vinlab/tests/conftest.py` (would otherwise trigger ruff F401 after removing `make_stress_profile`).

## Pre-existing changes preserved
Working tree was clean at start (`git status --porcelain` empty); no out-of-scope files were modified.

## Rollback
Undo uncommitted changes in the worktree (`git restore` on the 12 modified files and remove `apps/wired/audit_tasks/progress_notes/T-AUD-127.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-127.md`, and `C:/4DApp/recheck/T-AUD-127/after.json`).

## Remaining risks or uncertainties
None.
