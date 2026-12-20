# Result

## Status
completed

## Summary
Wired both GASLab fuel-trim inputs (`fuel_trim` = `stft_idle_pct + ltft_idle_pct` and `fuel_trim_high` = `stft_2500_pct + ltft_2500_pct`) in `apps/wired/wired/composition.py` from raw OBD inputs gated on OBDLab's `trim_analytics_gate == "VALID"` (R1–R3), and added the 5-case unit test suite `apps/wired/tests/test_t_aud_1044_gaslab_trims.py` (R4).

- **v7 Accuracy Suite (R5):**
  - Before (`BASE` `1ca1b548`, run `20261219_110158`): `Accuracy Cases: 120/274 passed (43.80%)`
  - After (run `20261219_110456`): `Accuracy Cases: 120/274 passed (43.80%)`
  - Cases whose pass/fail changed: none (`0` of `314` cases changed `outcome`; `case_014` remained `PASS` while clearing `abstained: True` → `False` and `differential_siblings`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T10:01:33Z | 2026-12-19T10:06:48Z | 5.2 | ABSENT |

## Files changed
- `apps/wired/wired/composition.py` (MODIFIED: R1 reorder `obd_output` before `gas_output` in `_diagnose`; R2 add `_gaslab_trims` after `_raw_obd_value`; R3 add `fuel_trim` and `fuel_trim_high` kwargs to `_run_gaslab` and pass both from `_diagnose` to `GasLabContext`, removing `gas_inputs.get("fuel_trim")`)
- `apps/wired/tests/test_t_aud_1044_gaslab_trims.py` (CREATED: R4 5-case spy test over `_WIDEBAND_RAW`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1044.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1044.md` (CREATED)

## Commands executed
- First action & preconditions (branch `agy/T-AUD-1044`, `BASE` `1ca1b548`, import path check with `PYTHONPATH=$PWD\labs\gaslab;$PWD\apps\wired`)
- BASE Verification steps 3–5 (`apps/wired` pytest, `apps/ui` pytest, `apps/wired/v7/run_suite.py`)
- Red-gate pytest on `BASE`: `tests/test_t_aud_1044_gaslab_trims.py`
- Static checks: `py_compile`, `ruff check`, `ruff check --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Mutant check: removed `trim_analytics_gate != "VALID"` in `_gaslab_trims`, ran `tests/test_t_aud_1044_gaslab_trims.py`, restored gate
- After Verification steps 1–6

## Validation evidence
- **Step 1 (`composition.py` counts):** BASE `1` and `0` → AFTER `0` (`gas_inputs.get("fuel_trim")`) and `1` (`def _gaslab_trims`).
- **Step 2 (scoped pytest `tests/test_t_aud_1044_gaslab_trims.py tests/test_composition.py`):** `14 passed in 1.80s`.
- **Step 3 (`apps/wired` pytest):** BASE `337 passed in 83.43s (0:01:23)` → AFTER `342 passed in 81.90s (0:01:21)` (+5 NEW cases, 0 failed/error).
- **Step 4 (`apps/ui` pytest):** BASE `172 passed in 28.57s` → AFTER `172 passed in 28.37s` (equal, 0 failed/error).
- **Step 5 (`apps/wired/v7/run_suite.py`):** BASE `Accuracy Cases: 120/274 passed (43.80%)` → AFTER `Accuracy Cases: 120/274 passed (43.80%)`; 0 pass/fail changes.
- **Step 6 (`git status --porcelain`):** Only the 4 authorised paths in `### Files to touch ###` (no git commit per worktree lane rule).
- **Red-gate on `BASE`:** `2 failed, 3 passed in 1.78s` — cases (a) and (b) failed (`Obtained: None`), cases (c), (d), and (e) passed.
- **Mutant check:** `2 failed, 3 passed in 1.84s` — cases (c) and (d) failed (`assert 21.0 is None`).
- **Static checks:** `py_compile` exit 0; `ruff check` All checks passed; `ruff check --select S` 0 findings in `composition.py`; `pyright` 0 errors on all new/edited lines.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Steps 1–5 all printed expected after-states (`0`/`1`, `14 passed`, `342 passed`, `172 passed`, `Accuracy Cases: 120/274 passed (43.80%)`); Step 6 shows only the 4 authorised files (worktree lane rule leaves committing to Cowork). |
| 2 | MET | `pytest -v tests/test_t_aud_1044_gaslab_trims.py` on `BASE` (`1ca1b548`): `2 failed, 3 passed in 1.78s` — cases (a) and (b) failed; (c), (d), and (e) passed. |
| 3 | MET | Modified/created paths are exclusively the 4 paths listed in `### Files to touch ###` (no commits run per worktree lane rule; Cowork commits on promotion). |

## Decisions the task did not specify
none

## Pre-existing changes preserved
none (starting worktree was clean on `BASE` `1ca1b548`).

## Rollback
In the worktree (before promotion): `git restore apps/wired/wired/composition.py` and remove the three new files (`apps/wired/tests/test_t_aud_1044_gaslab_trims.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1044.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1044.md`).

## Remaining risks or uncertainties
None in scope. Pre-existing `pyright` errors on untouched lines of `apps/wired/wired/composition.py` (lines 295, 431, 790–800) were left untouched per scope discipline.

Codex second review: APPROVE (`recheck/codex/T-AUD-1044_review.md`). Cowork re-ran Verification in the worktree: wired 342, ui 172, v7 120/274 (33 v7 cases carry both trim halves; 0 outcome changes).
