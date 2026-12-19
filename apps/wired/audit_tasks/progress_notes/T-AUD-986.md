# T-AUD-986 — Remove unread catalyst inputs from UI

## Baseline (`BASE = 590f09fa`)

- Start UTC: `2026-12-19T01:43:02Z`
- Branch: `agy/T-AUD-986` (worktree lane rule; expected)
- `git status --porcelain`: empty
- Preconditions: `checked` (all 5 target files present)
- Python import check (`PYTHONPATH=$PWD\apps\ui;$PWD\apps\wired`):
  - `ui_payload.__file__`: `C:\4DApp\.agy\T-AUD-986\apps\ui\ui_payload.py`
  - `wired.__file__`: `C:\4DApp\.agy\T-AUD-986\apps\wired\wired\__init__.py`

### Baseline Verification outputs on `BASE`

Step 1 (matches in `app.py`, `ui_payload.py`, `test_ui.py`, `test_t_aud_4s_raw_obd_ranges.py`):
```text
apps/ui/app.py:41:    ADV_CAT_MARGIN_MIN, ADV_CAT_MARGIN_MAX, ADV_CAT_INDEX_MIN, ADV_CAT_INDEX_MAX,
apps/ui/app.py:108:adv_mode06_catalyst_margin_pct = None
apps/ui/app.py:114:adv_pre_post_cat_hc_delta_ppm = None
apps/ui/app.py:115:adv_pre_post_cat_co_delta_pct = None
apps/ui/app.py:708:                    adv_mode06_catalyst_margin_pct = st.number_input("mode06_catalyst_margin_pct (%)", ...)
apps/ui/app.py:711:                    adv_pre_post_cat_hc_delta_ppm = st.number_input("pre_post_cat_hc_delta_ppm (ppm)", ...)
apps/ui/app.py:717:                    adv_pre_post_cat_co_delta_pct = st.number_input("pre_post_cat_co_delta_pct (%)", ...)
apps/ui/app.py:893:        "mode06_catalyst_margin_pct": adv_mode06_catalyst_margin_pct,
apps/ui/app.py:899:        "pre_post_cat_hc_delta_ppm": adv_pre_post_cat_hc_delta_ppm,
apps/ui/app.py:900:        "pre_post_cat_co_delta_pct": adv_pre_post_cat_co_delta_pct,
apps/ui/ui_payload.py:77:ADV_CAT_MARGIN_MIN = -1000.0
apps/ui/ui_payload.py:78:ADV_CAT_MARGIN_MAX = 100.0
apps/ui/ui_payload.py:547:    "mode06_catalyst_margin_pct": FieldHelp(
apps/ui/ui_payload.py:549:        min_val=ADV_CAT_MARGIN_MIN,
apps/ui/ui_payload.py:550:        max_val=ADV_CAT_MARGIN_MAX,
apps/ui/ui_payload.py:583:    "pre_post_cat_hc_delta_ppm": FieldHelp(
apps/ui/ui_payload.py:589:    "pre_post_cat_co_delta_pct": FieldHelp(
apps/ui/ui_payload.py:1150:        for field in ("pre_post_cat_hc_delta_ppm", "pre_post_cat_co_delta_pct"):
apps/ui/ui_payload.py:1222:            "mode06_catalyst_margin_pct",
apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py:20:    "mode06_catalyst_margin_pct": (U.ADV_CAT_MARGIN_MIN, U.ADV_CAT_MARGIN_MAX),
apps/ui/tests/test_ui.py:215, 221, 222, 262, 263, 268, 309, 311, 388, 486, 487, 498, 499, 500, 501
```

Step 3 (`apps/ui`): `171 passed in 22.41s`
Step 4 (`apps/wired`): `327 passed in 80.57s (0:01:20)`

## Readiness challenge

- (a) Starting state matches task: `BASE = 590f09fa` on `agy/T-AUD-986`, clean `git status`, all 5 target files present, `apps/ui` 171 passed, `apps/wired` 327 passed, Step 1 finds the exact three fields and `ADV_CAT_MARGIN` constants in the expected files.
- (b) Test fails for intended reason: `tests/test_t_aud_986_no_unread_catalyst_inputs.py` run on `BASE` before any production edit failed with `AssertionError: assert 'pre_post_cat_hc_delta_ppm' not in {'hc': 80, 'nox': 50, 'co': 0.3, 'co2': 14.8, ...}` (`1 failed in 0.27s`).
- (c) Independently derived decisive expected value compared with test: with R1 applied, `build_diagnose_payload` drops the two gas-delta loop fields and the `"mode06_catalyst_margin_pct"` OBD ferry entry, so none of the three keys appear in `payload["gas"]` or `payload["obd"]`, while `"catalyst_index_ratio"` remains `0.25`.
- (d) No contradiction or missing decision prevents implementation: all R1/R2 edits fit within `### Files to touch ###`; four minor sequencing/syntax details are recorded under `Assumptions worked past` below.
- (e) Teach-back: Remove `mode06_catalyst_margin_pct`, `pre_post_cat_hc_delta_ppm`, and `pre_post_cat_co_delta_pct` from `apps/ui/app.py` and `apps/ui/ui_payload.py` (along with unused `ADV_CAT_MARGIN_MIN/MAX`) and update the UI tests. The decisive check is that Verification Step 1 returns no output, `test_t_aud_986_no_unread_catalyst_inputs.py` fails on `BASE` and passes after R1 (and fails under the ferry-restore mutant), and both `apps/ui` and `apps/wired` suites pass.

## Assumptions worked past

1. `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py`: `apps/wired/wired/composition.py` (`wc._OBD_RAW_RANGES`) is out of scope until T-AUD-1026 and still carries `"mode06_catalyst_margin_pct"`. After removing `"mode06_catalyst_margin_pct"` from `_UI_RANGES`, `test_ranges_equal_the_ui_form` checks `{k: got[k] for k in _UI_RANGES} == _UI_RANGES` so every remaining UI range is strictly validated against `wc._OBD_RAW_RANGES` without mentioning `"mode06_catalyst_margin_pct"` (which would trip Step 1 grep).
2. `apps/ui/app.py`: removing the two gas-delta `st.number_input` lines leaves two empty `if gas_module:` blocks (lines 710 and 716); those two empty `if gas_module:` guard lines are removed to keep valid Python syntax, while the outer `if gas_module or obd_module:` expander guard is left untouched per R1 ("Change nothing else"). Unused imports `ADV_CAT_MARGIN_MIN`, `ADV_CAT_MARGIN_MAX`, `ADV_DELTA_HC_MIN`, `ADV_DELTA_HC_MAX`, `ADV_DELTA_CO_MIN`, `ADV_DELTA_CO_MAX` are removed from `app.py` and `test_ui.py` for clean ruff/Step 1; `ADV_DELTA_HC_MIN/MAX` and `ADV_DELTA_CO_MIN/MAX` definitions in `ui_payload.py` are left untouched per R1.
3. `apps/ui/tests/test_ui.py`: in `test_advanced_fields_mapping`, removing `pre_post_cat_hc_delta_ppm` and `pre_post_cat_co_delta_pct` leaves no mapped gas fields in `widgets`, so `payload` has no `"gas"` key; checking `"decel_co_pct" not in payload.get("gas", {})` preserves the `decel_co_pct` assertion without `KeyError`.
4. `apps/ui/tests/test_t_aud_780_d2.py`: keeping the parametrized `test_both_ticked_shows_both` (asserting `key not in keys` for `GAS_KEYS` and `key in keys` for `adv_stft_idle_pct`) preserves the test count so Step 3 equals `171 - 1 + 1 = 171 passed`.

## VERIFICATION GATE

- Verdict: **CLEAN**
- Red gate on `BASE` (`590f09fa`): `tests/test_t_aud_986_no_unread_catalyst_inputs.py` → `1 failed in 0.27s` (`AssertionError: assert 'pre_post_cat_hc_delta_ppm' not in {...}`).
- Mutant check (restore `"mode06_catalyst_margin_pct"` in `apps/ui/ui_payload.py` ferry list): `tests/test_t_aud_986_no_unread_catalyst_inputs.py` → `1 failed in 0.29s` (`AssertionError: assert 'mode06_catalyst_margin_pct' not in {...}`); mutant reverted.
- Static checks on all 6 touched `.py` files:
  - `py_compile`: exit 0
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m ruff check --select S`: 0 findings in `ui_payload.py` (only pre-existing S110 at `app.py:149` and S101 `assert` in test files)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)
- `### Verification ###` after edits:
  - Step 1 (grep across `apps/ui/*.py` excluding `test_t_aud_986_` and `test_t_aud_780_d2`): no output (PASS)
  - Step 2 (`tests/test_t_aud_986_no_unread_catalyst_inputs.py`): `1 passed in 0.26s` (PASS)
  - Step 3 (`apps/ui` suite): `171 passed in 22.92s` (base 171 - 1 deleted + 1 NEW = 171 passed; PASS)
  - Step 4 (`apps/wired` suite): `327 passed in 76.65s (0:01:16)` (same as base 327 passed; PASS)
  - Step 5 (`git status --porcelain`): shows only the 8 files authorized in `### Files to touch ###` (no commits per worktree lane rule; Cowork commits on promotion).

## CODE REVIEW

- **Scope (PASS):** Only the 6 `.py` files and 2 task artifacts listed in `### Files to touch ###` were modified or created. Out-of-scope files (`apps/wired/v7/load_corpus.py`, `apps/wired/wired/composition.py`, `labs/comlab/comlab/schemas/ingestion.py`, `catalyst_index_ratio`, other ferried fields) are untouched.
- **Contracts (PASS):** All three unread catalyst inputs (`mode06_catalyst_margin_pct`, `pre_post_cat_hc_delta_ppm`, `pre_post_cat_co_delta_pct`) and unused `ADV_CAT_MARGIN_MIN/MAX` constants are removed from `apps/ui/app.py` and `apps/ui/ui_payload.py`. No new fields or magic numbers introduced.
- **Boundaries (PASS):** No cross-lab imports added; `apps/ui` and `apps/wired` boundaries unchanged.
- **Tests (PASS):** `test_t_aud_986_no_unread_catalyst_inputs.py` exercises `build_diagnose_payload` directly, fails on `BASE`, passes after R1, and kills the ferry-restore mutant. `test_t_aud_780_d2.py` exercises the real Streamlit form via `AppTest` and confirms the two gas-delta widgets are absent.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T01:43:02Z | 2026-12-19T01:49:07Z | 6.1 | ABSENT |
