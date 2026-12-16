# T-AUD-917 Progress Note

- Task: `apps/wired/audit_tasks/T-AUD-917_logic_fix_ui_drop_dead_lambda_high_key_917(1).md`
- Source defect: `T-AUD-780 D1` (`audit/logic_20261213/triage/S6.md:34`)
- Branch: `agy/T-AUD-917` (worktree lane rule; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `0541d451`

## Baseline

First action (`2026-12-16T22:30:34Z`):
- `git status --porcelain`: clean (empty)
- `git branch --show-current`: `agy/T-AUD-917`
- `git rev-parse --short HEAD`: `0541d451`
- Preconditions (`apps/ui/app.py`, `apps/ui/4DLab_UI_FieldMap.md`): `checked`
- Import check (`PYTHONPATH=$PWD\apps\ui`): `C:\4DApp\.agy\T-AUD-917\apps\ui\ui_payload.py`
- Baseline UI suite (`apps/ui`, `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider -q`): `169 passed in 24.53s`

## Readiness challenge

- (a) Starting state matches task: `BASE` is `0541d451` on `agy/T-AUD-917`, `git status --porcelain` is clean, `apps/ui/app.py:295-298` contains `"gas_lambda_high"` in `GAS_WIDGET_KEYS`, `apps/ui/4DLab_UI_FieldMap.md:327-333` lists 6 fields with `Measured λ maps to GasLabPayload.high_idle_lambda`, and the baseline UI suite is `169 passed`.
- (b) Test fails for intended reason: `test_every_gas_widget_key_is_rendered_number_input` in `apps/ui/tests/test_t_aud_917_gas_widget_keys.py` failed on `BASE` before editing `app.py` with `AssertionError: GAS_WIDGET_KEYS not rendered as number_input: ['gas_lambda_high']` (`1 failed, 1 passed in 1.55s`).
- (c) Independently derived decisive expected value compared with test: `apps/ui/app.py:484-491` renders 6 low-idle gas `number_input` widgets (`gas_co`, `gas_o2`, `gas_co2`, `gas_nox`, `gas_hc`, `gas_lambda`) and `apps/ui/app.py:501-507` renders 5 high-idle gas `number_input` widgets (`gas_co_high`, `gas_o2_high`, `gas_co2_high`, `gas_nox_high`, `gas_hc_high`) — 11 rendered gas `number_input` widgets total, matching `GAS_WIDGET_KEYS` once `"gas_lambda_high"` is removed.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Remove the dead `"gas_lambda_high"` key from `GAS_WIDGET_KEYS` in `apps/ui/app.py` and update `apps/ui/4DLab_UI_FieldMap.md` §6 from 6 fields to 5 fields noting that high-idle λ is computed by GASLab. The decisive check is an AppTest with `GASLab` ticked asserting every key in `GAS_WIDGET_KEYS` matches a rendered `number_input`.

## Assumptions worked past

- In `apps/ui/4DLab_UI_FieldMap.md`, `### Files to touch ###` specifies `(MODIFY: §6 header and its measured-lambda lines only)`. Only line 327 (§6 header) and lines 332–333 (the 6-field / Measured λ paragraph) were edited; the `?` guide quote at line 337 and the overview table at line 35 were left untouched to stay strictly within the pinned edit scope.
- `apps/ui/app.py` executes Streamlit top-level calls on import, so `test_t_aud_917_gas_widget_keys.py` reads `GAS_WIDGET_KEYS` from `apps/ui/app.py` via `ast.parse` + `ast.literal_eval` (matching the existing `ast.parse` pattern in `apps/ui/tests/test_ui.py`).

## Red gate (on BASE)

Command: `PYTHONPATH=$PWD\apps\ui PYTHONDONTWRITEBYTECODE=1` in `apps/ui`: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_t_aud_917_gas_widget_keys.py`
Output:
- `FAILED tests/test_t_aud_917_gas_widget_keys.py::test_every_gas_widget_key_is_rendered_number_input`
- `AssertionError: GAS_WIDGET_KEYS not rendered as number_input: ['gas_lambda_high']`
- `1 failed, 1 passed in 1.55s`

## VERIFICATION GATE

- Verdict: `CLEAN`
- `py_compile` (`apps/ui/app.py`, `apps/ui/tests/test_t_aud_917_gas_widget_keys.py`): exit `0`
- `ruff check` (`apps/ui/app.py`, `apps/ui/tests/test_t_aud_917_gas_widget_keys.py`): `All checks passed!` (exit `0`)
- `ruff check --select S`: 0 findings on changed lines (pre-existing `S110` at `apps/ui/app.py:153`; `S101` pytest `assert` in test file)
- `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe apps/ui/tests/test_t_aud_917_gas_widget_keys.py`: `0 errors, 0 warnings, 0 informations`
- Scoped new test (`apps/ui/tests/test_t_aud_917_gas_widget_keys.py`): `2 passed in 1.62s` (previous decisive failure `GAS_WIDGET_KEYS not rendered as number_input: ['gas_lambda_high']` resolved)
- Verification step 1 (`apps/ui` full suite): `171 passed in 22.39s` (baseline `169 passed` + 2 new tests, 0 failed, 0 errors, no R3 re-pins)
- Verification step 2 (`git status --porcelain`): only this row's write scope (`apps/ui/app.py`, `apps/ui/4DLab_UI_FieldMap.md`, `apps/ui/tests/test_t_aud_917_gas_widget_keys.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-917.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-917.md`); uncommitted per worktree lane rule (Cowork commits on promotion).

## CODE REVIEW

- Axis 1 (Scope — BLOCKING): PASS. Every changed line traces to R1 and R2 (`apps/ui/app.py:297` removes `"gas_lambda_high"` from `GAS_WIDGET_KEYS`; `apps/ui/4DLab_UI_FieldMap.md:327-334` updates §6 header to 5 fields and replaces the measured-λ sentence with the R1 text; `apps/ui/tests/test_t_aud_917_gas_widget_keys.py` adds the AppTest check). No drive-by edits; probes and ledger untouched.
- Axis 2 (Contracts — BLOCKING): PASS. No new fields added; dead key removed.
- Axis 3 (Provenance — BLOCKING): PASS. No new numeric literals introduced.
- Axis 4 (Boundaries — BLOCKING): PASS. No cross-lab imports; UI-only change.
- Axis 5 (Tests): PASS. No network; uses Streamlit `AppTest` via copied `_app()` helper; verified Red on `BASE` and Green after R1.
- Axis 6 (Structural craft — WARNING): PASS. Minimal diff, clean helper decomposition.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-16T22:30:34Z | 2026-12-16T22:33:00Z | 2.4 | ABSENT |
