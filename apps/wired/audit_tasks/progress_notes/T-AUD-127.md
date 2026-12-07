# T-AUD-127 — VINLab per-vehicle stress-idle target: U.2 -> R51 from rated speed -> 3750

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-127` (expected per `T-AUD-127.go.txt` lane rule instead of `fix/T-AUD-127`), `git status --porcelain` clean, `labs/vinlab/tests/unit/test_stress_rpm.py` has 6 `def test_` lines, preconditions `checked`, and Verification step 1 before edits prints P1 before (`403 passed, 8 skipped in 10.01s`).
(b) test fails for intended reason: `stress_idle_rpm` currently uses the `(euro, induction, fuel_delivery, displacement, horizon)` table and `VinDNA.stress_idle_rpm_target` defaults to `3000`, so the R3/R4/R5 tests calling `stress_idle_rpm(noise_rpm=..., rated_rpm=...)` and asserting `3750` default / U.2 / R51 targets fail before the R1/R2/R5 production edits.
(c) independently derived decisive expected value compared with test: from `IDLE_RPM_SOLUTION.md` decision 3 and UNECE R51 03 Annex 3 3.2.5.3.2.1 with COMLab bounds `[2800, 5000]`: `(4500, None) -> 4500`; `(2500, 6000) -> 3750` (2500 < 2800 skipped, 5000 < 6000 < 7500 gives 3750); `(None, 4000) -> round(0.75 * 4000) = 3000`; `(None, 8000) -> round(0.5 * 8000) = 4000`; `(None, 3000) -> 3750` (`round(0.75 * 3000) = 2250 < 2800` falls back to `STRESS_DEFAULT = 3750`); `(None, None) -> 3750`. Matches R3 and R4.
(d) no contradiction or missing decision prevents implementation: R1-R5 specify every constant, signature, caller edit, test case, fixture value, and mutant; `VinDNA` and `decoder.py` already resolve `_noise_rpm` and `_rated_rpm`.
(e) teach-back: Replace VINLab's euro/induction `stress_idle_rpm` table with the per-vehicle `noise_rpm -> R51(rated_rpm) -> 3750` chain bounded to `[2800, 5000]`, change `VinDNA.stress_idle_rpm_target` default to `3750`, and update the unit tests and pre-refactor fixtures per R1-R5. The decisive checks are P1 (`404 passed, 8 skipped`), P2 (`27 passed`, `193 passed`, `80 passed`), ruff + grep `0`, corpus delta P3 (`changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`), and mutants M1-M4 failing their targeted tests.

## Assumptions worked past
- Lane rule (`C:\4DApp\.agy\T-AUD-127.go.txt`): running in git worktree `C:\4DApp\.agy\T-AUD-127` on branch `agy/T-AUD-127` rather than `fix/T-AUD-127`; no `git commit`, `git push`, `git switch`, or `git checkout` will be run, and RESULT omits the git branch/log paste.

## Design notes (before first edit)
- Signature & constants (`labs/vinlab/vinlab/overlay/stress_rpm.py`):
  - `STRESS_MIN = 2800`, `STRESS_MAX = 5000`, `STRESS_DEFAULT = 3750`
  - `stress_idle_rpm(noise_rpm: int | None, rated_rpm: int | None) -> int` (raises nothing; pure int return)
  - `__all__ = ["STRESS_DEFAULT", "STRESS_MAX", "STRESS_MIN", "stress_idle_rpm"]`
- Boundary cases: `noise_rpm` is `None`, `< 2800` (e.g. `1NZ-FE` 2500), `== 2800`, `== 5000`, `> 5000`; `rated_rpm` is `None`, `<= 0`, `<= 5000` (with `0.75 * rated_rpm` below 2800 e.g. 3000 -> 2250, or in band e.g. 4000 -> 3000), `5000 < rated_rpm < 7500` (returns 3750), `>= 7500` (with `0.5 * rated_rpm` in band e.g. 8000 -> 4000, or above 5000).
- Approach chosen: exact R1-R5 implementation; rejected any fallback to `horizon` or `euro` when `noise_rpm`/`rated_rpm` are absent or out of band (replaces the unsourced euro/horizon table with `STRESS_DEFAULT = 3750`).

## Red gate
- Updated `tests/conftest.py`, `tests/unit/test_stress_rpm.py`, `tests/unit/test_euro_unknown_horizon.py`, `tests/unit/test_decode_isolation.py`, `tests/unit/test_models.py`, and the four `tests/fixtures/vindna_pre_refactor/*.json` files before production edits.
- Scoped pytest (`tests/unit/test_stress_rpm.py tests/unit/test_euro_unknown_horizon.py tests/unit/test_decode_isolation.py tests/unit/test_models.py`): `18 failed, 24 passed in 3.59s` (6 `TypeError` on `noise_rpm` kwarg in `test_stress_rpm.py`, 10 `AssertionError` in `test_euro_unknown_horizon.py`, 1 `AssertionError` in `test_decode_isolation.py`, 1 `AssertionError` in `test_models.py`).

## Mutants (M1-M4, each run by hand then reverted)
- **M1** (delete `STRESS_MIN <=` in R1 step 1): `tests/unit/test_stress_rpm.py` → `1 failed, 5 passed in 0.35s`; `test_u2_below_band_falls_back_to_r51_from_rated_rpm` failed (`assert 2500 == 3750`). Reverted.
- **M2** (`0.75` → `0.5` in R1 step 2): `tests/unit/test_stress_rpm.py` → `1 failed, 5 passed in 0.32s`; `test_r51_low_rated_speed_uses_three_quarters` failed (`assert 3750 == 3000`). Reverted.
- **M3** (`STRESS_DEFAULT = 3500`): `tests/unit/test_stress_rpm.py` → `2 failed, 4 passed in 0.36s`; `test_missing_both_returns_default` and `test_r51_below_band_falls_back_to_default` failed (`assert 3500 == 3750`). Reverted.
- **M4** (R2 `decoder.py` passes `noise_rpm=None`): `tests/unit/test_euro_unknown_horizon.py` → `1 failed, 16 passed in 3.18s`; `test_stress_target_takes_vref_noise_rpm` failed (`assert 3750 == 4500`). Reverted.

## VERIFICATION GATE
- Step 1 (`labs/vinlab` pytest): PASS — before: `403 passed, 8 skipped in 10.01s`; after: `404 passed, 8 skipped in 10.43s` (P1).
- Step 2 (`labs/dnalab`, `apps/wired/tests`, `apps/ui` pytest with `PYTHONPATH=$PWD/labs/vinlab`): PASS — `27 passed in 0.49s`, `193 passed in 10.72s`, `80 passed in 7.70s` (P2).
- Step 3 (`ruff check --no-cache` on 8 touched `.py` files + `grep -c -e make_stress_profile -e Horizon labs/vinlab/vinlab/overlay/stress_rpm.py`): PASS — `All checks passed!`, `0`.
- Step 4 (`verdicts.py` -> `C:/4DApp/recheck/T-AUD-127/after.json`, `corpus_delta.py`): PASS — `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` (P3).
- Additional checks: `py_compile` clean; `ruff check --no-cache --select S` on `stress_rpm.py`, `decoder.py`, `models.py` clean (`All checks passed!`); `pyright` on all 8 `.py` files (`0 errors, 0 warnings, 0 informations`).

## CODE REVIEW
- R1-R5 implemented within declared write scope; all numeric literals in `stress_rpm.py` and `models.py` carry source citations (`IDLE_RPM_SOLUTION.md` decision 3, `UNECE R51 03 Annex 3 3.2.5.3.2.1`, `labs/comlab/comlab/schemas/ingestion.py`).
- `Horizon` block in `decoder.py` preserved untouched (`resolved_horizon` and `euro_unknown` flag unchanged); `make_stress_profile` and unused `Horizon` imports removed from `stress_rpm.py` and `conftest.py`.
- All four `vindna_pre_refactor/*.json` fixtures updated solely on `"stress_idle_rpm_target"` (`3750`).
- Out-of-scope items (`target_rpm_u2` rename, VINLab docs, COMLab/OBDLab downstream changes, `vref.db` data) untouched.

## Time
phase | start (UTC) | end (UTC) | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-07T14:43:26Z | 2026-12-07T14:54:00Z | 10.6 | ABSENT
