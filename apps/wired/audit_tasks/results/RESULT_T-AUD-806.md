# Result

## Status
completed

## Summary
Fixed zero-carbon `lambda_chem()` behaviour in `labs/gaslab/gaslab/brettschneider.py` (defect T-AUD-673 D4) so pure-air samples (`carbon_sum == 0` with `o2 > 0`) return `math.inf` per `GAS_VOCABULARY.md` §6.1 while all-zero samples (`carbon_sum == 0` and `o2 == 0`) retain the `1.0` sentinel. `process.py` already clamps `math.inf` to `2.5` via `min(max(lambda_val, 0.5), 2.5)` and required no edit (R2). Updated the matching zero-carbon lines in `LLD_GASLab.md` and `DLD_GASLab.md` (R1b), audited all unclamped `lambda_chem(` callers in `resolution.py` and `rule_engine.py` (R3, all `safe`), and added four unit tests in `labs/gaslab/tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py` (R4).

## Files changed
- `labs/gaslab/gaslab/brettschneider.py` (MODIFIED: `import math`; `if carbon_sum == 0:` returns `math.inf` when `o2 > 0`, else `1.0`, with comment citing both rows of `GAS_VOCABULARY §6.1`)
- `labs/gaslab/docs/LLD_GASLab.md` (MODIFIED: updated zero-carbon pseudocode line and `carbon_sum == 0` bullet)
- `labs/gaslab/docs/DLD_GASLab.md` (MODIFIED: updated `if carbon_sum == 0:` pseudocode line)
- `labs/gaslab/tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py` (CREATED: 4 unit tests per R4)
- `apps/wired/audit_tasks/progress_notes/T-AUD-806.md` (CREATED: baseline, readiness challenge, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-806.md` (CREATED: this file)

`labs/gaslab/gaslab/process.py` was not modified (R2: existing `min(max(lambda_val, 0.5), 2.5)` clamps `math.inf` to `2.5` cleanly).

## Commands executed
- Baseline First action & Preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD` (`95fb180a`), precondition file checks (`checked`).
- Baseline Verification 1-2:
  - `C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/logic_20261213/probes/T-AUD-673/D4.py` → `REPRO D4 lambda_chem(pure_air)=1.0 cranking_validity=VALID o2_bias=O2_SENSOR_BIASED_LOW vs lean ceiling 2.5 (o2_bias=None)`
  - `(cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q)` → `330 passed, 1 skipped, 4 deselected in 13.95s`
- Red gate:
  - `(cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py)` → `2 failed, 2 passed in 0.47s`
- Static checks on `labs/gaslab/gaslab/brettschneider.py` and `labs/gaslab/tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py`:
  - `py_compile`: exit 0
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m ruff check --select S`: 0 issues in `brettschneider.py` (5× S101 `assert` in test file)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)
- After Verification 1-4:
  - Step 1: `NOREPRO D4`
  - Step 2: `334 passed, 1 skipped, 4 deselected in 13.92s`
  - Step 3: `282 passed in 34.20s`
  - PIN check (`test_t_aud_723_bdd_orphans.py -k test_all_zero_sample_lambda_sentinel_and_invalid`): `1 passed, 8 deselected in 0.40s`
  - Step 4: `git status --porcelain` (only files listed in `### Files to touch ###`)

## Validation evidence

### R3 — Unclamped `lambda_chem(` call sites audit

Every unclamped call site in `labs/gaslab/gaslab/resolution.py` and `labs/gaslab/gaslab/rule_engine.py` was inspected and is used strictly in bound/order comparisons (no arithmetic or payload output):

| File:Line | Context | Verdict |
|---|---|---|
| `labs/gaslab/gaslab/resolution.py:166` | `_rpm_route_matches`: `"lambda": lambda_chem(reading)` checked via `_value_within_bounds` (`>=` / `<=`) | `safe` |
| `labs/gaslab/gaslab/resolution.py:329` | `apply_differentiators`: `lchem_high = lambda_chem(reading_high)` checked via `0.985 <= lchem_high <= 1.015` | `safe` |
| `labs/gaslab/gaslab/resolution.py:343` | `apply_differentiators`: `lchem_idle = lambda_chem(reading)` checked via chained range comparisons and `lchem_high > lchem_idle` | `safe` |
| `labs/gaslab/gaslab/resolution.py:344` | `apply_differentiators`: `lchem_high = lambda_chem(reading_high)` checked via range comparisons (`<=`, `<`, `>`) | `safe` |
| `labs/gaslab/gaslab/resolution.py:502` | `apply_differentiators`: `lchem = lambda_chem(reading)` checked via `0.98 <= lchem <= 1.02` | `safe` |
| `labs/gaslab/gaslab/resolution.py:503` | `apply_differentiators`: `lchem_high = lambda_chem(reading_high)` checked via `0.98 <= lchem_high <= 1.02` | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:118` | `_signature_values`: `"lambda": lambda_chem(reading)` checked via `_signature_matches` (`min <= val <= max`) | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:354` | `_apply_explicit_rules`: `lchem = lambda_chem(reading)` checked via `1.08 <= lchem <= 1.18` and `1.03 <= lchem <= 1.08` | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:362` | `_apply_explicit_rules`: `lchem_high = lambda_chem(reading_high)` checked via `1.03 <= lchem_high <= 1.09` | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:377` | `_apply_explicit_rules`: `lchem_high = lambda_chem(reading_high)` checked via `1.01 <= lchem_high <= 1.05` | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:421` | `_apply_explicit_rules`: `0.75 <= lambda_chem(reading) <= 0.88` | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:424` | `_apply_explicit_rules`: `lchem_high = lambda_chem(reading_high)` checked via `lchem_high > ...` and `0.85 <= lchem_high <= 0.95` | `safe` |
| `labs/gaslab/gaslab/rule_engine.py:428` | `_apply_explicit_rules`: `lchem_high > lambda_chem(reading)` | `safe` |

### Probe & suite transition
- Probe D4: `REPRO D4 lambda_chem(pure_air)=1.0 cranking_validity=VALID o2_bias=O2_SENSOR_BIASED_LOW vs lean ceiling 2.5 (o2_bias=None)` → `NOREPRO D4`
- GASLab suite: `330 passed, 1 skipped, 4 deselected` → `334 passed, 1 skipped, 4 deselected`
- `apps/wired` suite: `282 passed`

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Steps 1-3 print the after-state each names | MET | Step 1: `NOREPRO D4`; Step 2: `334 passed, 1 skipped, 4 deselected in 13.92s`; Step 3: `282 passed in 34.20s` |
| 2 | Diff lists only paths named in `### Files to touch ###` | MET | Only `brettschneider.py`, `LLD_GASLab.md`, `DLD_GASLab.md`, `test_t_aud_673_d4_zero_carbon_lambda.py`, `progress_notes/T-AUD-806.md`, and `results/RESULT_T-AUD-806.md` touched (confirmed by `git status --porcelain`) |

## Decisions the task did not specify
- Audited and listed all 13 `lambda_chem(` call expressions across `resolution.py` (6) and `rule_engine.py` (7), rather than only 5 and 6, to ensure complete coverage of R3.

## Pre-existing changes preserved
none (starting worktree was clean at `95fb180a`).

## Rollback
No commits were made in this worktree (Cowork commits on promotion). To undo locally: restore the three modified files (`labs/gaslab/gaslab/brettschneider.py`, `labs/gaslab/docs/LLD_GASLab.md`, `labs/gaslab/docs/DLD_GASLab.md`) and remove the three created files (`labs/gaslab/tests/unit/test_t_aud_673_d4_zero_carbon_lambda.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-806.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-806.md`).

## Remaining risks or uncertainties
none.
