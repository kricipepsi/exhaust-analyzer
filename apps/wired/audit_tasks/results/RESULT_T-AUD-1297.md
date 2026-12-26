# Result

## Status
completed

## Summary
Implemented T-AUD-1297 (VIN G1 + DNA G3 narrowing) in `apps/ui/` so the selected DNA mode has one owner and the default-spec banner is only shown for a `HIGH` decode:
- **R1 (`apps/ui/ui_payload.py`):** gated `raw_inputs["vin"]` on `widgets.get("dna_module")`, emitting `UNKNOWNVIN0000000` when the DNA module is off.
- **R2 (`apps/ui/app.py`):** removed the unconditional 5-line `st.success(...)` default-spec banner; inside `if dna.confidence.value == "HIGH":`, emit `st.success(f"Decoded: {dna.make} {dna.model_year}")` and reset `vin_input = ""` when `not use_decoded_dna`.
- **R3 (`apps/ui/tests/test_t_aud_1297_vin_mode.py`):** created the 4 tests verbatim from the spec.

No git commit, push, switch, or checkout was executed per lane rules (`T-AUD-1297.go.txt`); Cowork commits and promotes from `agy/T-AUD-1297` into `audit-T-AUD-fixes-20261211`.

## Files changed
- `apps/ui/ui_payload.py` (modified: R1, lines 1071-1072)
- `apps/ui/app.py` (modified: R2, lines 338-344)
- `apps/ui/tests/test_t_aud_1297_vin_mode.py` (created: R3)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1297.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1297.md` (created)

## Commands executed
- First action baseline (PowerShell): UTC clock (`2026-12-26T18:59:05Z`), `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1297`), `git rev-parse --short HEAD` (`a45bd4e9`), `Select-String` counts (`1`, `1`).
- BASE checks: `apps/ui/tests` (`210 passed in 25.43s`); `build_diagnose_payload({'vin': 'VF7SA5FR8AW511081', 'dna_module': False})['vin']` (`VF7SA5FR8AW511081`).
- Red gate: `pytest -p no:cacheprovider -q tests/test_t_aud_1297_vin_mode.py` (`4 failed in 3.26s`).
- Inner loop: `py_compile` (exit 0), `py -m ruff check` (`All checks passed!`, exit 0), `py -m ruff check --select S` (no new non-test findings; pre-existing `app.py:151` `S110` and 7 pytest `S101` asserts), `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (`0 errors, 0 warnings, 0 informations`, exit 0).
- `### Verification ###` steps 1-4 (PowerShell equivalents).

## Validation evidence
- Step 1: `0` (`engine_displacement_liters}L` in `apps/ui/app.py`), `1` (`vin if (vin and widgets.get("dna_module"))` in `apps/ui/ui_payload.py`).
- Step 2: `214 passed in 29.55s` (BASE was `210 passed in 25.43s`; 4 new R3 tests now pass; no `failed`).
- Step 3: `UNKNOWNVIN0000000` (BASE was `VF7SA5FR8AW511081`).
- Step 4: `git status --porcelain` lists only the 5 paths in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 (P2 & P3) | MET | `apps/ui/tests/test_t_aud_1297_vin_mode.py` failed 4/4 at BASE and passes inside `apps/ui/tests` (`214 passed in 29.55s`) |
| 2 (P4) | MET | Step 3 printed `UNKNOWNVIN0000000` (BASE: `VF7SA5FR8AW511081`) |
| 3 (P1) | MET | Step 2 printed `214 passed in 29.55s` (BASE: `210 passed in 25.43s`) |
| 4 (write scope) | MET | Step 4 `git status --porcelain` shows only the 5 paths in `### Files to touch ###` |

## Decisions the task did not specify
- Ran `### Verification ###` commands using Windows PowerShell 5.1 equivalents (`Select-String`, `Push-Location`/`Pop-Location`, `$env:PYTHONDONTWRITEBYTECODE='1'`) matching the shell environment; exact patterns and assertions preserved.
- Skipped git commit and RESULT branch/log paste per `T-AUD-1297.go.txt` lane rules.

## Pre-existing changes preserved
None; starting `git status --porcelain` was empty.

## Rollback
From the worktree root: `git restore apps/ui/ui_payload.py apps/ui/app.py` and remove `apps/ui/tests/test_t_aud_1297_vin_mode.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1297.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1297.md`.

## Remaining risks or uncertainties
- Accepted side effect noted in task context: for a rejected HIGH decode, the result's input echo displays `UNKNOWNVIN0000000`.
- `ruff check --select S` reports pre-existing `S110` at `apps/ui/app.py:151` (untouched) and standard pytest `S101` asserts in the spec-exact R3 test file.
