# Result

## Status
completed

## Summary
Implemented T-AUD-1160 (GASLab G8): in `labs/gaslab/gaslab/resolution.py::apply_differentiators`, replaced the T-AUD-994 guard so that when `reading_high is None` or `sample_validity(reading_high) == SampleValidity.INVALID`, both `WORN_PISTON_RINGS` and `WORN_VALVE_SEALS` are removed from `survivors` (`WORN_ENGINE` stays only where its own signature matched; VALID dual-idle readings still route to both leaves). Updated the 6 R2 test files (7 cases, adding P2 dual-idle reachability probes with `WIDEBAND` DNA), added `labs/gaslab/tests/unit/test_t_aud_1160_idle_only_no_wear_part.py`, and resynced the `gaslab-code` register CSVs.

## Files changed
- `labs/gaslab/gaslab/resolution.py` (MODIFY: R1, +4/-3 lines)
- `labs/gaslab/tests/fixtures/test_synthetic_grid_probes.py` (MODIFY: R2.1, +1/-1 lines)
- `labs/gaslab/tests/unit/test_resolution.py` (MODIFY: R2.2, R2.3, +6/-7 lines)
- `labs/gaslab/tests/unit/test_rule_engine.py` (MODIFY: R2.4, R2.5, +4/-6 lines)
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py` (MODIFY: R2.6, +13 lines)
- `labs/gaslab/tests/unit/test_validators.py` (MODIFY: R2.6, +13 lines)
- `labs/gaslab/tests/unit/test_t_aud_1160_idle_only_no_wear_part.py` (CREATE: R-test)
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (MODIFY: step 7 resync, +18/-18 lines)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (MODIFY: step 7 resync, +18/-18 lines)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFY: step 7 resync, +18/-18 lines)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1160.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1160.md` (CREATE)

## Commands executed
All commands ran from `C:\4DApp\.agy\T-AUD-1160` in PowerShell with `PY=C:\4DApp\.venv\Scripts\python.exe`, `PYTHONDONTWRITEBYTECODE=1`, and `PYTHONPATH` set to the worktree's `labs\gaslab;labs\comlab;labs\obdlab;apps\wired;apps\ui`.
- First action & preconditions: UTC clock, `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git rev-parse HEAD`, precondition file existence and grep count.
- R-test on `BASE`: `python -c "import gaslab; print(gaslab.__file__)"` and `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1160_idle_only_no_wear_part.py` (from `labs/gaslab`).
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:\4DApp\.venv\Scripts\python.exe` on all 7 touched `.py` files.
- Verification step 1: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1160_idle_only_no_wear_part.py` (from `labs/gaslab`).
- Verification step 2: `pytest -p no:cacheprovider -q` (from `labs/gaslab`).
- Verification step 3: `pytest -p no:cacheprovider -q` (from `apps/wired`).
- Verification step 4: `pytest -p no:cacheprovider -q` (from `labs/comlab`) followed by `git restore labs/comlab/registry/docs/case_library.html`.
- Verification step 5: `pytest -p no:cacheprovider -q tests` (from `apps/ui`).
- Verification step 6: `python v7/run_suite.py` (from `apps/wired`), filtered for `Accuracy Cases`.
- Verification step 7: `PYTHONIOENCODING=utf-8 python -I apps/wired/audit_tasks/codeaudit/resync_register.py --register gaslab-code --base 41a632b864d3f3440e48cf10f0c2462a72fa6595 --apply`.
- Verification step 8: `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`.
- Verification step 9: `git status --porcelain` and `git diff --stat`.

## Validation evidence
- `gaslab.__file__`: `C:\4DApp\.agy\T-AUD-1160\labs\gaslab\gaslab\__init__.py`
- Step 1 (BASE): `2 failed, 3 passed in 0.78s` (`EXIT=1`; `p1_rings_edge_co2_14.5` got `WORN_PISTON_RINGS`, `p1_seals_edge_co2_14.4` got `WORN_VALVE_SEALS`).
- Step 1 (after): `5 passed in 0.42s` (`EXIT=0`).
- Step 2 (GASLab): `734 passed, 1 skipped, 5 deselected in 47.39s` (`EXIT=0`; 730 - 1 removed edge probe + 5 new cases = 734).
- Step 3 (wired): `393 passed in 87.31s (0:01:27)` (`EXIT=0`).
- Step 4 (comlab): `1725 passed, 5 skipped in 13.76s` (`EXIT=0`).
- Step 5 (ui): `210 passed in 33.48s` (`EXIT=0`).
- Step 6 (v7): `Accuracy Cases: 128/270 passed (47.41%)` (`EXIT=0`).
- Step 7 (resync): `RESYNC gaslab-code base=41a632b864d3f3440e48cf10f0c2462a72fa6595 moved 18 changed 0 gone 0 claims re-keyed 18 crosscheck rows 18` (`EXIT=0`).
- Step 8 (register sweep): `49 passed in 9.59s` (`EXIT=0`).
- Step 9 (`git status --porcelain`): only the 11 files above (plus this RESULT file).
- Static checks: `py_compile` `EXIT=0`; `ruff check` `All checks passed!` (`EXIT=0`); `ruff check --select S` clean in `resolution.py` (only `S101` asserts in test files); `pyright` reported 0 errors in edited/added lines and 1 pre-existing error on untouched `labs/gaslab/tests/unit/test_validators.py:612` (`"dna" is possibly unbound`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1: on `BASE` `2 failed, 3 passed in 0.78s` (both P1 NEW cases failed with `WORN_PISTON_RINGS`/`WORN_VALVE_SEALS`); after: `5 passed in 0.42s` (P1, P2). |
| 2 | MET | Step 2: `734 passed, 1 skipped, 5 deselected`; Step 3: `393 passed`; Step 4: `1725 passed, 5 skipped`; Step 5: `210 passed`; Step 6: `Accuracy Cases: 128/270 passed (47.41%)` (P3, P4, P5). |
| 3 | MET | Step 7: `RESYNC gaslab-code base=41a632b864d3f3440e48cf10f0c2462a72fa6595 moved 18 changed 0 gone 0 claims re-keyed 18 crosscheck rows 18`; Step 8: `49 passed in 9.59s` (P6). |
| 4 | MET | Step 9 (`git status --porcelain`): only paths listed in `### Files to touch ###`. |

## Decisions the task did not specify
- In `test_rule_engine_reachability.py` and `test_validators.py`, default `_dna()` uses `upstream_o2_type="NARROWBAND"`, so the new P2 dual-idle probes explicitly pass `_dna(upstream_o2_type="WIDEBAND")` per R2.6 ("with the P2 WIDEBAND DNA").
- Removed the unused `from gaslab.family_map import SIGNATURE_TO_FAMILY` import in `test_t_aud_635_severe_idle_band_idle_only_stays_mechanical_wear` so `ruff check` passes.
- Git branch/log paste skipped per `T-AUD-1160.go.txt` lane rules (Cowork commits and promotes `agy/T-AUD-1160` into `audit-T-AUD-fixes-20261211`).

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
No commits were created by this lane. To undo, run `git restore` on the 9 modified files and remove the 3 untracked files listed in `## Files changed`.

## Remaining risks or uncertainties
- Pre-existing `pyright` error on untouched `labs/gaslab/tests/unit/test_validators.py:612` (`"dna" is possibly unbound`).
- Individual v7 case deltas (`EXP-N029`, `PDF-4G-05`) were not separately diffed beyond confirming `Accuracy Cases: 128/270 passed (47.41%)`.
