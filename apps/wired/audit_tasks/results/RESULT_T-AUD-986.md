# Result

## Status
completed

## Summary
Removed the three unread catalyst inputs (`mode06_catalyst_margin_pct`, `pre_post_cat_hc_delta_ppm`, `pre_post_cat_co_delta_pct`) and the unused `ADV_CAT_MARGIN_MIN`/`ADV_CAT_MARGIN_MAX` constants from the UI layer (`apps/ui/app.py` and `apps/ui/ui_payload.py`), updated the three existing UI test files per R2, and added `apps/ui/tests/test_t_aud_986_no_unread_catalyst_inputs.py`. All verification gates passed with zero regressions.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T01:43:02Z | 2026-12-19T01:49:07Z | 6.1 | ABSENT |

## Files changed
- `apps/ui/app.py` (modified: R1 removals + unused constant imports)
- `apps/ui/ui_payload.py` (modified: R1 removals + `ADV_CAT_MARGIN_MIN`/`ADV_CAT_MARGIN_MAX` removal)
- `apps/ui/tests/test_ui.py` (modified: R2 removals)
- `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py` (modified: R2 removals + UI-subset range check)
- `apps/ui/tests/test_t_aud_780_d2.py` (modified: R2 rework asserting gas-delta widgets absent)
- `apps/ui/tests/test_t_aud_986_no_unread_catalyst_inputs.py` (created: R2 NEW test)
- `apps/wired/audit_tasks/progress_notes/T-AUD-986.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-986.md` (created)

## Commands executed
- Baseline First action & preconditions (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, file checks, `ui_payload`/`wired` import path check)
- Baseline Verification steps 1, 3 (`apps/ui` pytest), 4 (`apps/wired` pytest) on `BASE = 590f09fa`
- Red-gate pytest run of `tests/test_t_aud_986_no_unread_catalyst_inputs.py` on `BASE`
- Inner-loop checks (`py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, scoped pytest)
- Mutant check of `tests/test_t_aud_986_no_unread_catalyst_inputs.py` with `"mode06_catalyst_margin_pct"` restored in `ui_payload.py`
- Final Verification steps 1–5 (`PYTHONPATH=$PWD\apps\ui;$PWD\apps\wired`, `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`)

## Validation evidence
- **Baseline (`BASE = 590f09fa`):**
  - Step 1: matches in `apps/ui/app.py`, `apps/ui/ui_payload.py`, `apps/ui/tests/test_ui.py`, `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py`
  - Step 3 (`apps/ui`): `171 passed in 22.41s`
  - Step 4 (`apps/wired`): `327 passed in 80.57s (0:01:20)`
- **Red gate on `BASE`:** `tests/test_t_aud_986_no_unread_catalyst_inputs.py` → `1 failed in 0.27s` (`AssertionError: assert 'pre_post_cat_hc_delta_ppm' not in {...}`)
- **Mutant check:** restoring `"mode06_catalyst_margin_pct"` in `ui_payload.py` → `1 failed in 0.29s` (`AssertionError: assert 'mode06_catalyst_margin_pct' not in {...}`)
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!` (exit 0); `pyright` `0 errors, 0 warnings, 0 informations` (exit 0)
- **After edits (`### Verification ###`):**
  - Step 1: no output
  - Step 2: `1 passed in 0.26s`
  - Step 3: `171 passed in 22.92s`
  - Step 4: `327 passed in 76.65s (0:01:16)`
  - Step 5: `git status --porcelain` shows only the 8 authorized paths in `### Files to touch ###` (uncommitted per agy worktree lane rule; Cowork commits on promotion)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1 returned no output; Step 2 `1 passed in 0.26s`; Step 3 `171 passed in 22.92s` (171 - 1 + 1); Step 4 `327 passed in 76.65s`; Step 5 shows only the 8 authorized paths (no commits per worktree lane rule). |
| 2 | MET | `tests/test_t_aud_986_no_unread_catalyst_inputs.py` ran on `BASE = 590f09fa` before R1 edits and failed (`1 failed in 0.27s`, `pre_post_cat_hc_delta_ppm` present in `payload["gas"]`). Also killed the `"mode06_catalyst_margin_pct"` ferry-restore mutant (`1 failed in 0.29s`). |
| 3 | MET | `git status --porcelain` lists only the 8 paths named in `### Files to touch ###`. |

## Decisions the task did not specify
1. `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py`: changed `test_ranges_equal_the_ui_form` to compare `{k: got[k] for k in _UI_RANGES} == _UI_RANGES` because `apps/wired/wired/composition.py` (`_OBD_RAW_RANGES`) is out of scope until T-AUD-1026 and still includes `"mode06_catalyst_margin_pct"`.
2. `apps/ui/app.py`: removed the two empty `if gas_module:` guard lines left behind after deleting the two gas-delta `st.number_input` widgets (required for valid Python syntax), and removed unused imports of `ADV_CAT_MARGIN_*`, `ADV_DELTA_HC_*`, `ADV_DELTA_CO_*` from `app.py` and `test_ui.py`; left `ADV_DELTA_HC_*`/`ADV_DELTA_CO_*` definitions in `ui_payload.py` and the outer `if gas_module or obd_module:` guard untouched per R1 ("Change nothing else").
3. `apps/ui/tests/test_ui.py`: used `payload.get("gas", {})` for the `decel_co_pct` assertion because `test_advanced_fields_mapping` no longer sends any mapped gas field.
4. `apps/ui/tests/test_t_aud_780_d2.py`: kept the parametrized `test_both_ticked_shows_both` asserting absence for `GAS_KEYS` and presence for `adv_stft_idle_pct` so the test count matches `171 - 1 + 1 = 171`.

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `BASE = 590f09fa`).

## Rollback
Revert the modified files (`git restore apps/ui/app.py apps/ui/ui_payload.py apps/ui/tests/test_ui.py apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py apps/ui/tests/test_t_aud_780_d2.py`) and remove the created files (`apps/ui/tests/test_t_aud_986_no_unread_catalyst_inputs.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-986.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-986.md`).

## Remaining risks or uncertainties
`apps/wired/wired/composition.py` (`_OBD_RAW_RANGES` and `_raw_obd_value`), `labs/comlab/comlab/schemas/ingestion.py`, and `apps/wired/v7/load_corpus.py` still carry the three fields by design until follow-up rows T-AUD-1027 and T-AUD-1026 land; `test_ranges_equal_the_ui_form` can be tightened back to full-dict equality in T-AUD-1026 once `composition.py` drops `"mode06_catalyst_margin_pct"`.

## Cowork review correction (2026-12-19)
Second review (`recheck/reviews/T-AUD-986-R_review.md`, Opus read-only, APPROVE-WITH-NOTES) finding 1 upheld, and its cause is a Cowork spec defect: R2 told the row to delete `test_mode06_min_margin_equals_the_app_literal`, which tests the live `mode06_min_margin_pct` field, not a removed one, and the range assertion was narrowed to a subset. Cowork restored `test_t_aud_4s_raw_obd_ranges.py` to base and removed only the `mode06_catalyst_margin_pct` entry, keeping full equality with that key excluded. ui 172 passed.
