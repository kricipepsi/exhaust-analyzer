# Result

## Status
completed

## Summary
Removed the dead `"gas_lambda_high"` key from `GAS_WIDGET_KEYS` in `apps/ui/app.py`, updated `apps/ui/4DLab_UI_FieldMap.md` §6 from 6 fields to 5 fields with the R1 high-idle λ note, and added `apps/ui/tests/test_t_aud_917_gas_widget_keys.py` verifying via Streamlit `AppTest` that every key in `GAS_WIDGET_KEYS` names a rendered `number_input` when `GASLab` is ticked. No R3 re-pins were required.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-16T22:30:34Z | 2026-12-16T22:33:00Z | 2.4 | ABSENT |

## Files changed
- `apps/ui/app.py` (MODIFIED: removed `"gas_lambda_high"` from `GAS_WIDGET_KEYS` at line 297)
- `apps/ui/4DLab_UI_FieldMap.md` (MODIFIED: updated §6 header to 5 fields and replaced the measured-λ sentence with the R1 text at lines 327–334)
- `apps/ui/tests/test_t_aud_917_gas_widget_keys.py` (CREATED: AppTest verifying every `GAS_WIDGET_KEYS` entry is a rendered `number_input` with `GASLab` ticked, plus guard for the 6 low-idle + 5 high-idle gas inputs)
- `apps/wired/audit_tasks/progress_notes/T-AUD-917.md` (CREATED: baseline, readiness challenge, Red gate, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-917.md` (CREATED: this result)

## Commands executed
1. First action & preconditions (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, file checks)
2. Import path check (`PYTHONPATH=$PWD\apps\ui` → `C:\4DApp\.agy\T-AUD-917\apps\ui\ui_payload.py`) and baseline `apps/ui` pytest suite (`169 passed in 24.53s`)
3. Red gate on `BASE`: `pytest -p no:cacheprovider -q tests/test_t_aud_917_gas_widget_keys.py` (`1 failed, 1 passed in 1.55s`)
4. Inner loop after R1: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright`, and `pytest -p no:cacheprovider -q tests/test_t_aud_917_gas_widget_keys.py` (`2 passed in 1.62s`)
5. Diff review (`git diff`), full `apps/ui` pytest suite (`171 passed in 22.39s`), and final `### Verification ###` steps

## Validation evidence
- **Baseline (`BASE` `0541d451`):** `apps/ui` pytest suite: `169 passed in 24.53s`; `git status --porcelain`: empty.
- **Red gate on `BASE`:** `FAILED tests/test_t_aud_917_gas_widget_keys.py::test_every_gas_widget_key_is_rendered_number_input` with `AssertionError: GAS_WIDGET_KEYS not rendered as number_input: ['gas_lambda_high']` (`1 failed, 1 passed in 1.55s`).
- **After R1:**
  - `tests/test_t_aud_917_gas_widget_keys.py`: `2 passed in 1.62s` (previous failure absent).
  - Full `apps/ui` suite (`PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider -q`): `171 passed in 22.39s` (baseline 169 + 2 new tests; 0 failed, 0 errors).
  - `py_compile`: exit `0`; `ruff check`: `All checks passed!`; `pyright` on new test: `0 errors, 0 warnings, 0 informations`.
  - `git status --porcelain`: shows only this row's 5 write-scope paths (uncommitted per agy worktree lane rule; Cowork commits on promotion).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints `171 passed` (baseline 169 + 2 new tests, 0 failed, 0 errors); step 2 `git status --porcelain` shows only this row's 5 authorized paths (no commits made per agy worktree lane rule). |
| 2 | MET | `test_every_gas_widget_key_is_rendered_number_input` failed on `BASE` (`0541d451`) with `AssertionError: GAS_WIDGET_KEYS not rendered as number_input: ['gas_lambda_high']`, recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-917.md`; guard test passed on `BASE`. |
| 3 | MET | Only paths in `### Files to touch ###` were modified/created (uncommitted per agy worktree lane rule; Cowork commits on promotion). |

## Decisions the task did not specify
- In `apps/ui/4DLab_UI_FieldMap.md`, `### Files to touch ###` pinned `(MODIFY: §6 header and its measured-lambda lines only)`, so only line 327 (§6 header) and lines 332–333 (the measured-λ paragraph) were edited; the `?` guide quote at line 337 ("Same six fields as low idle") and the overview table at line 35 ("6 (fixed, DNA-independent)") were left untouched to respect the narrow write scope.
- `test_t_aud_917_gas_widget_keys.py` extracts `GAS_WIDGET_KEYS` from `apps/ui/app.py` via `ast.parse` + `ast.literal_eval` rather than importing `app.py` directly (which executes top-level Streamlit calls outside `AppTest`).

## Pre-existing changes preserved
None (`git status --porcelain` was clean at `BASE` `0541d451`).

## Rollback
In this worktree (`agy/T-AUD-917`), revert with `git restore apps/ui/app.py apps/ui/4DLab_UI_FieldMap.md` and remove the three created files (`apps/ui/tests/test_t_aud_917_gas_widget_keys.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-917.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-917.md`).

## Remaining risks or uncertainties
- `apps/ui/4DLab_UI_FieldMap.md` line 35 (overview table) and line 337 (`?` guide quote) still mention 6 fields; left untouched per `### Files to touch ###` ("§6 header and its measured-lambda lines only").
- Probe `audit/logic_20261213/probes/T-AUD-780/D1.py` intentionally stays REPRO (out of scope per R1; Cowork re-cuts it).

## Cowork review note (2026-12-17)
- Second review (Opus 5.5, read-only claude -p; agy third-party quota out): APPROVE WITH CORRECTIONS, recheck/codex/T-AUD-917_review.md. Corrections outside R1 (FieldMap :35 overview row and :338 guide text still say 6) go to a successor docs row.
- Cowork ran the new test on a git-archive copy of 0541d451: the decisive test fails with `[gas_lambda_high]`.
