# T-AUD-883 progress note

Task: `apps/wired/audit_tasks/T-AUD-883_logic_fix_ui_advanced_channel_gate_883(2).md` (plan: NONE).
Defect: T-AUD-780 D2 (`audit/logic_20261213/triage/S5.md:15`).

## Baseline (First action, 2026-12-15T15:23:37Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE = 3c6739e7`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on BASE:
  - Step 1: `REPRO D2 widget adv_stft_idle_pct shown and set to 15.0, payload keys ['gas', 'overrides', 'triage', 'vin'] carry no stft_idle_pct vs a field shown only when its channel is sent (FieldMap section 1.2)`
  - Step 2: `160 passed in 19.78s`
  - Step 3: empty.

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `3c6739e7`, probe REPRO, 160 passed.
- (b) The NEW test fails on BASE for the R1 reason: with GASLab only, the `adv_stft_idle_pct` widget renders (the expander opens on `gas_module or obd_module`, `app.py:690`, and renders every field).
- (c) Expected value, derived from `ui_payload.py:1148-1153` and `:1160-1284`: the gas channel sends `pre_post_cat_hc_delta_ppm` and `pre_post_cat_co_delta_pct` only; every other expander field (C2 trims and catalyst, C3, C6, C5, C4, C9, readiness, counters, `km_since_clear`, `clear_counters_unsupported`) is sent only under `obd_module`. So GASLab-only shows exactly the two `adv_pre_post_cat_*` widgets; OBDLab-only shows no `adv_pre_post_cat_*` widget.
- (d) No contradiction prevents implementation. One SOFT finding: the probe cannot print `NOREPRO D2` after a correct fix (see `## Assumptions worked past`).
- (e) Teach-back: inside the Advanced expander, gate the two `pre_post_cat_*` widgets on `gas_module` and every other widget on `obd_module`, so a field renders only when its channel is sent. The decisive check is the NEW AppTest file: GASLab-only shows no `adv_stft_idle_pct`, OBDLab-only shows no `adv_pre_post_cat_*`, both show both.

## Assumptions worked past

- SOFT (UNSATISFIABLE), recorded in `T-AUD-883.blocker.json`: the probe `audit/logic_20261213/probes/T-AUD-780/D2.py:18` calls `at.number_input(key="adv_stft_idle_pct").set_value(15.0)`. Streamlit `WidgetList.__call__` raises `KeyError(key)` when no widget has that key (`streamlit/testing/v1/element_tree.py:279-284`). After a correct fix the widget is absent (R2 demands it), so the probe ends in `KeyError: 'adv_stft_idle_pct'` and never reaches `print("NOREPRO D2")`. Chosen interpretation: implement the fix R1/R2 define, do not edit the probe (Out of scope), and report Verification step 1 with its actual output. The reviewer can fix the probe and rerun it; no accepted output changes.
- The defaults for every `adv_*` variable already exist at `app.py:108-144`, so an ungated-out widget leaves its value `None` (or `"—"`, `{}`, `False`), which `build_diagnose_payload` omits. No new default is needed.
- Approach chosen: wrap the gas pair and the OBD widgets in `if gas_module:` / `if obd_module:` inside the existing columns. Rejected: hiding whole sections or splitting the expander in two, because that changes the layout beyond R1.

## Red gate (NEW test on BASE app.py, before the fix)

`cd apps/ui && pytest -p no:cacheprovider -q tests/test_t_aud_780_d2.py` -> `2 failed, 3 passed in 4.10s`:
- `test_gas_only_shows_no_obd_field`: `AssertionError: assert 'adv_stft_idle_pct' not in {'adv_bidirectional_fuel_response_ok_bool', ...}`
- `test_obd_only_shows_no_gas_delta`: `AssertionError: assert not {'adv_pre_post_cat_co_delta_pct', 'adv_pre_post_cat_hc_delta_ppm'}`
- The 3 `test_both_ticked_shows_both` guards pass on BASE, as the task allows.

This run is also the mutant. It is "R1 reverted" (BASE `app.py`, same test file), and the decisive cases fail.

## VERIFICATION GATE

- Step 1 (`D2.py | tail -1`): `KeyError: 'adv_stft_idle_pct'` (base: `REPRO D2 ...`). This is not `NOREPRO D2`: a SOFT UNSATISFIABLE finding, recorded in `T-AUD-883.blocker.json`. A throwaway copy, `C:/4DApp/recheck/T-AUD-883/D2_guarded.py`, has one change: it skips `set_value` on an absent widget. That copy prints `NOREPRO D2`.
- Step 2 (`cd apps/ui && pytest -q | tail -1`): `165 passed in 20.83s` (base 160 + 5 NEW). No failed or error, and no re-pin.
- Step 3 (`git status --porcelain`): after commit 1, no line for `apps/ui/app.py` or the test. The lines that belong to parallel rows were left alone: ` M labs/comlab/comlab/schemas/ingestion.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-879.md`, `?? labs/comlab/tests/test_t_aud_778_d1.py`.
- Task-end gate (skill):
  - `py_compile`: OK.
  - `ruff check`: "All checks passed!".
  - `ruff check --select S`: S110 at `app.py:153` already exists on BASE (1 finding on `git show 3c6739e7:apps/ui/app.py`). S101 in the test is the suite's normal style (`test_t_aud_266_counters_unsupported.py` has 8).
  - pyright: `0 errors, 0 warnings`.
  - Deployed-layout import: `import ok`.
  - NOT RUN: `baseline.sh` and `isolation.py`. No lab or wired file was touched; the diff is only in `apps/ui`, which step 2 covers.
  - Anti-orphan: no new name.
- Verdict: CLEAN-WITH-FINDINGS. There is one soft spec finding on the probe, and every in-scope code gate passed.

## CODE REVIEW

- Scope: `git diff -w 3c6739e7 1bedc6e7 -- apps/ui/app.py` adds 8 lines. These are `if obd_module:` / `if gas_module:` in the three C2 columns, plus one `if obd_module:` (with a comment) around C3..C9. The rest of the diff is re-indentation. No widget, label, key, bound or default changed, and `ui_payload.py` is not edited.
- Contracts: the split matches `ui_payload.py`. The gas block (`:1149-1153`) sends the two `pre_post_cat_*` deltas. The OBD block (`:1160-1284`) sends every other expander field, including readiness, the counters, `km_since_clear` and `clear_counters_unsupported`.
- Absent values: a gated-out widget keeps its default from `app.py:108-144`, which the payload omits. No value is filled in.
- The T-AUD-857 gate on `adv_downstream_o2_v` is unchanged. It now sits inside the OBD gate, which is where the payload sends that field.
- Provenance: no new number.
- Test: AppTest only, no network. It reads every `adv_*` widget key (number_input, selectbox and checkbox).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T15:23:37Z | 2026-12-15T15:27:26Z | 3 (`date -u` arithmetic) | ABSENT |
