# T-AUD-260 — basic mode reads PID $13 O2 locations (app row, tier 3, PLAN STAGE)

## Readiness challenge

- **(a) Starting state matches task:** `git branch --show-current` prints `agy/T-AUD-260` (expected per `T-AUD-260.go.txt` lane rules); `git status --porcelain` is empty; `apps/ui/app.py` has 1 line matching `FALLBACK ATTR & GATES DETERMINATION` (line 357); all four precondition files exist (`checked`); baseline suites pass at pinned values `P1 = 117 passed in 13.67s` (`apps/ui`) and `P2 = 195 passed in 10.76s` (`apps/wired`).
- **(b) Test fails for intended reason:** `apps/ui/tests/test_t_aud_260_pid13_basic_mode.py` and `apps/wired/tests/test_t_aud_260_bank_override.py` do not exist yet; once authored against R1–R4, the UI test fails on `ImportError` (`derive_pid13_o2_gates`, `PID13_SENSOR_KEYS` absent from `ui_payload`) and missing `pid13_*` checkboxes in `app.py`, while the wired test fails because `apps/wired/wired/composition.py::_diagnose` ignores `overrides["number_of_banks"]`.
- **(c) Independently derived decisive expected value compared with test:** Under SAE J1979 Mode $01 PID $13 (bits 0–3 bank 1 sensors 1–4, bits 4–7 bank 2 sensors 1–4; sensor 1 pre-cat, sensor 2 post-cat), having no box ticked preserves basic-mode defaults `(1, False)`, ticking either bank-2 sensor (`B2S1` or `B2S2`) sets `banks = 2`, and ticking either sensor-2 box (`B1S2` or `B2S2`) sets `downstream_o2_present = True`, matching all 7 rule cases and R2–R3.
- **(d) No contradiction or missing decision prevents implementation:** R1–R4 define the widget keys, labels, caption, tooltip text, pure-function rules, `overrides["number_of_banks"]` transport, and test coverage without contradiction.
- **(e) Teach-back:** In basic mode (no active HIGH VIN decode), render four `PID $13` O2 sensor checkboxes before `# FALLBACK ATTR & GATES DETERMINATION` in `apps/ui/app.py`, derive bank count and downstream O2 presence in `apps/ui/ui_payload.py`, and forward `overrides["number_of_banks"]` into `vin_dna["number_of_banks"]` in `apps/wired/wired/composition.py` so OBDLab and GasLab see one consistent bank count. The decisive checks are the `n = 16` new tests (`u = 13` UI, `w = 3` wired) plus mutant checks on every rule branch, HIGH-decode guard, and `composition.py` override application.

## Assumptions worked past

- Lane rules in `T-AUD-260.go.txt` override the dispatch header's branch name (`agy/T-AUD-260` instead of `fix/T-AUD-260`), forbid git commits, and restrict this run to the PLAN STAGE only (creating only `apps/wired/audit_tasks/progress_notes/T-AUD-260.md`).
- When no `pid13_*` box is ticked in basic mode, `overrides["number_of_banks"]` is omitted so existing tests asserting `"overrides" not in payload` (when `dna_module=False`) and `overrides == {"upstream_o2_type": "NARROWBAND"}` (in `test_t_aud_4o_partial_decode_basic_mode.py`) remain untouched; when any `pid13_*` box is ticked in basic mode, `overrides["number_of_banks"]` carries the derived count (`1` or `2`).

## Plan

### Files to touch (build stage)
1. `apps/ui/app.py` (MODIFY): R1 input checkboxes (`pid13_b1s1`, `pid13_b1s2`, `pid13_b2s1`, `pid13_b2s2`) rendered only in basic mode before `# FALLBACK ATTR & GATES DETERMINATION`; basic-mode gates computed via `derive_pid13_o2_gates`; `pid13_*` keys added to assembled `widgets` dict.
2. `apps/ui/ui_payload.py` (MODIFY): R1 `FIELD_HELP["pid13_o2_present"]`, `PID13_SENSOR_KEYS` constant, R2 pure function `derive_pid13_o2_gates(widgets)`, and R3 `build_diagnose_payload` integration (`overrides["number_of_banks"]`, `obd["number_of_banks"]`, `downstream_o2_v` gate, respecting HIGH-decode precedence).
3. `apps/wired/wired/composition.py` (MODIFY): R3 `overrides.get("number_of_banks")` applied to `vin_dna["number_of_banks"]` alongside `upstream_o2_type` and `de_cat` (with `# consumer:` comment).
4. `apps/ui/tests/test_t_aud_260_pid13_basic_mode.py` (CREATE): R4 UI & payload tests (`u = 13`).
5. `apps/wired/tests/test_t_aud_260_bank_override.py` (CREATE): R4 wired override tests (`w = 3`).
6. `apps/wired/audit_tasks/progress_notes/T-AUD-260.md` (MODIFY in build stage: add Verification, Mutant checks, Time, Code Review).
7. `apps/wired/audit_tasks/results/RESULT_T-AUD-260.md` (CREATE in build stage).

### Approach and open choices

1. **R1 checkbox placement and basic-mode condition (`apps/ui/app.py`):**
   - *Option taken:* Render the PID $13 caption `"O2 sensors present (Mode $01 PID $13)"` and the four checkboxes (`B1S1`, `B1S2`, `B2S1`, `B2S2` with keys `pid13_b1s1`, `pid13_b1s2`, `pid13_b2s1`, `pid13_b2s2`, `value=False`, `help=FIELD_HELP["pid13_o2_present"].get_tooltip()`) in `st.sidebar` immediately after the `if dna_module:` VIN Lookup block and immediately before `# FALLBACK ATTR & GATES DETERMINATION`, guarded by `if not (dna_module and use_decoded_dna and dna):`. When not in basic mode (HIGH decode active), bind local variables `pid13_b1s1 = pid13_b1s2 = pid13_b2s1 = pid13_b2s2 = False`. Layout uses `st.columns(2)` (row 1: `B1S1`, `B1S2`; row 2: `B2S1`, `B2S2`) so labels fit cleanly in the sidebar.
   - *Option rejected:* Placing the checkboxes inside `with st.expander("🔍 VIN Lookup"):` — rejected because unchecking `dna_module` hides the VIN Lookup expander while still leaving the form in basic mode (`else:` branch at line 369). Placing them immediately before line 357 covers every basic-mode state (blank VIN, invalid VIN, out-of-era VIN, PARTIAL/NONE decode, HIGH decode with `use_decoded_dna` unticked, and `dna_module=False`).
   - *Tooltip (`apps/ui/ui_payload.py`):* Add `"pid13_o2_present": FieldHelp(explanation="SAE J1979 Mode $01 PID $13: bits 0-3 bank 1 sensors 1-4, bits 4-7 bank 2; sensor 1 is before the catalyst, sensor 2 after it.", options=["Checked", "Unchecked"])`.

2. **R2 pure rule function (`apps/ui/ui_payload.py`):**
   - *Signature & return type:*
     ```python
     PID13_SENSOR_KEYS: tuple[tuple[str, str], ...] = (
         ("pid13_b1s1", "B1S1"),
         ("pid13_b1s2", "B1S2"),
         ("pid13_b2s1", "B2S1"),
         ("pid13_b2s2", "B2S2"),
     )

     def derive_pid13_o2_gates(widgets: dict[str, Any]) -> tuple[int, bool]:
     ```
     Raises no exceptions.
   - *Rule & boundary cases:*
     - Check if HIGH decode is active in `widgets`: `is_high = bool(widgets.get("dna_module") and widgets.get("use_decoded_dna") and widgets.get("vin_confidence") == "HIGH")`. Wait: when called standalone from `app.py`'s basic-mode `else:` branch, `widgets` only contains `{k: val for k, val in ...}` (or `vin_confidence` is absent / not `"HIGH"`), so `is_high` is `False`; if a caller passes a HIGH-decode `widgets` dict directly to `derive_pid13_o2_gates`, returning `(int(widgets.get("active_number_of_banks") or 1), bool(widgets.get("active_downstream_o2_present")))` ensures even standalone calls ignore the boxes on HIGH decode.
     - Read `b1s1`, `b1s2`, `b2s1`, `b2s2` via `bool(widgets.get(k))` (absent key, `None`, `False` -> `False`).
     - If none of the 4 boxes is ticked (`not (b1s1 or b1s2 or b2s1 or b2s2)`): return `(1, False)` (basic-mode defaults unchanged).
     - Otherwise: `banks = 2 if (b2s1 or b2s2) else 1`; `downstream = bool(b1s2 or b2s2)`; return `(banks, downstream)`.
   - *Option rejected:* Returning `None` when no box is ticked — rejected because R2 specifies "with no box ticked, the basic-mode defaults stay exactly as they are (1 bank, no downstream O2)", and returning `(1, False)` directly gives `app.py` the exact two gate values without duplicating defaults.
   - *`build_diagnose_payload(widgets)` integration:*
     - Compute `is_high_decode = bool(widgets.get("dna_module") and widgets.get("use_decoded_dna") and widgets.get("vin_confidence") == "HIGH")`.
     - Compute `any_pid13 = any(bool(widgets.get(k)) for k, _ in PID13_SENSOR_KEYS)`.
     - In basic mode (`not is_high_decode`) when `any_pid13` is `True`:
       - `num_banks, downstream_present = derive_pid13_o2_gates(widgets)`
       - `overrides["number_of_banks"] = num_banks` (R3)
     - In HIGH mode or when `any_pid13` is `False`:
       - `num_banks = int(widgets.get("active_number_of_banks") or 1)`
       - `downstream_present = bool(widgets.get("active_downstream_o2_present"))`
       - No `number_of_banks` entry added to `overrides`.
     - Use `num_banks` and `downstream_present` consistently for `obd["number_of_banks"]`, bank-2 OBD trims (`shrtft2`, `longft2`), `obd["downstream_o2_v"]`, and extended freeze-frame gating (`short_term_ft2`, `long_term_ft2`, `o2_voltage_b1s1`).
     - *Why this option over reading only `active_number_of_banks` in `build_diagnose_payload`:* Unit tests that call `build_diagnose_payload(widgets)` directly with `pid13_b2s1=True` (without running Streamlit `app.py` to recompute `active_number_of_banks`) get consistent `obd["number_of_banks"] == 2`, `downstream_o2_v`, and `overrides["number_of_banks"] == 2`, while HIGH-decode widget sets still ignore `pid13_*` completely.

3. **R3 path to `vin_dna["number_of_banks"]` and complete reader list:**
   - *Path:* `app.py` (R1 checkboxes) -> `ui_payload.py::build_diagnose_payload` sets `raw_inputs["overrides"]["number_of_banks"] = num_banks` when any PID $13 box is ticked in basic mode -> `apps/wired/wired/composition.py::_diagnose` applies it right after `decode_vin` / `build_vehicle_dna` / `_build_fallback_vin_dna` and right beside `upstream_o2_type` and `de_cat` (lines 192–201):
     ```python
     nb_override = overrides.get("number_of_banks")
     if isinstance(nb_override, int) and not isinstance(nb_override, bool) and nb_override in (1, 2):
         vin_dna["number_of_banks"] = nb_override
         # consumer: GASLab DNA view number_of_banks (_build_gas_dna_view)
     ```
     `_build_echo_audit` (line 261) automatically echoes `override_number_of_banks` in the `vehicle_context` group.
   - *Every reader of `vin_dna["number_of_banks"]` (verified across `apps/` and `labs/`):*
     1. `apps/wired/wired/composition.py::_build_gas_dna_view` (line 533: `number_of_banks=int(vin_dna.get("number_of_banks") or 1)`) -> builds `GasLabDnaView(number_of_banks=...)` (`labs/gaslab/gaslab/dna_view.py:30`), which `labs/gaslab/gaslab/resolution.py::_resolve_dna_field` can inspect via `getattr(dna, attr, None)` for any `dna_gate` or `differentiator_edges` referencing `number_of_banks`.
     2. Outside `apps/wired` (standalone COMLab path only, not called by `composition.py`): `labs/comlab/comlab/core/horizon_context_injector.py::HorizonContextInjector.from_vehicle_dna` reads `vehicle_dna.vin_dna.number_of_banks` (line 79) from the typed `VinDNA` model (`labs/comlab/comlab/schemas/ingestion.py:94`) into `HorizonContext.number_of_banks`.
     3. Note on other `composition.py` builders: `_build_metadata`, `_build_obd_dna_view`, and `_build_dtc_dna_view` do **not** read `vin_dna["number_of_banks"]`; `_obd_required_keys` and OBDLab (`pid_ingestion_validator.py`, `sensor_signal_translator.py`, `trim_vector_aggregator.py`) read `obd_inputs["number_of_banks"]` instead.
   - *Option rejected:* Reading `obd_inputs["number_of_banks"]` inside `_build_gas_dna_view` — rejected because GasLab can run without OBD (`obd_inputs is None`), and `composition.py` already routes hardware overrides through `raw_inputs["overrides"]` applied to `vin_dna` before any lab reads `vin_dna`.

### R4 tests and named mutants

**UI tests — `apps/ui/tests/test_t_aud_260_pid13_basic_mode.py` (`u = 13` tests):**
1–7. `test_derive_pid13_o2_gates_cases` (`@pytest.mark.parametrize`, 7 cases):
   - Case 1 (no box `{}` -> `(1, False)`): kills mutant changing default `banks` to `2` or default `downstream` to `True`.
   - Case 2 (`B1S1` only -> `(1, False)`): kills mutant returning `banks=2` or `downstream=True` on any ticked box.
   - Case 3 (`B1S2` only -> `(1, True)`): kills mutant omitting `pid13_b1s2` from `downstream = b1s2 or b2s2`.
   - Case 4 (`B2S1` only -> `(2, False)`): kills mutant omitting `pid13_b2s1` from `banks = 2 if (b2s1 or b2s2) else 1`, or setting `downstream=True` on `b2s1`.
   - Case 5 (`B2S2` only -> `(2, True)`): kills mutant omitting `pid13_b2s2` from either `banks` or `downstream`.
   - Case 6 (`B2` only: `B2S1 + B2S2` -> `(2, True)`): kills mutant using `!=` / XOR between `b2s1` and `b2s2`.
   - Case 7 (all four ticked -> `(2, True)`): kills mutant requiring `b1*` unticked for bank 2.
8. `test_pid13_field_help_tooltip`: asserts `FIELD_HELP["pid13_o2_present"].get_tooltip()` covers PID $13 bits 0–3 bank 1, bits 4–7 bank 2, sensor 1 pre-catalyst, sensor 2 post-catalyst. Kills mutant dropping or altering `FIELD_HELP["pid13_o2_present"]`.
9. `test_apptest_basic_mode_pid13_renders_and_gates_fields`: `AppTest` in basic mode asserts `pid13_b1s1`, `pid13_b1s2`, `pid13_b2s1`, `pid13_b2s2` render unticked, `obd_stft2`/`obd_ltft2`/`obd_o2_dn` are absent, then ticks `pid13_b2s1` and `pid13_b1s2`, reruns, and asserts `obd_stft2`, `obd_ltft2`, and `obd_o2_dn` render. Kills mutant placing checkboxes after `# FALLBACK ATTR & GATES DETERMINATION` or ignoring `derive_pid13_o2_gates` in `app.py`.
10. `test_apptest_high_decode_hides_pid13_boxes`: `AppTest` with HIGH-decode VIN `VF7SA5FR8AW511081` (`use_decoded_dna` checked) asserts none of `pid13_b1s1..pid13_b2s2` render. Kills mutant removing the `if not (dna_module and use_decoded_dna and dna):` guard in `app.py`.
11. `test_payload_pid13_unticked_preserves_basic_defaults`: `build_diagnose_payload` with no PID $13 boxes ticked sends `obd["number_of_banks"] == 1`, omits `downstream_o2_v`, and omits `number_of_banks` from `overrides`. Kills mutant unconditionally emitting `overrides["number_of_banks"]`.
12. `test_payload_pid13_ticked_sends_banks_and_override`: `build_diagnose_payload` in basic mode with `pid13_b2s1=True`, `pid13_b1s2=True`, `obd_shrtft2=1.0`, `obd_longft2=1.0`, `obd_downstream_o2_v=0.65` (even with `active_number_of_banks=1`, `active_downstream_o2_present=False`) sends `obd["number_of_banks"] == 2`, `obd["shrtft2"] == 1.0`, `obd["longft2"] == 1.0`, `obd["downstream_o2_v"] == 0.65`, and `overrides["number_of_banks"] == 2`. Kills mutant omitting `overrides["number_of_banks"]` or skipping `derive_pid13_o2_gates` in `build_diagnose_payload`.
13. `test_payload_high_decode_ignores_pid13_boxes`: HIGH-decode widget set (`dna_module=True`, `use_decoded_dna=True`, `vin_confidence="HIGH"`, `active_number_of_banks=1`, `active_downstream_o2_present=False`) with `pid13_b2s1=True`, `pid13_b1s2=True`, `obd_downstream_o2_v=0.65` sends `obd["number_of_banks"] == 1`, omits `downstream_o2_v`, and omits `number_of_banks` from `overrides`. Kills mutant applying PID $13 overrides/gates without checking `not is_high_decode`.

**Wired tests — `apps/wired/tests/test_t_aud_260_bank_override.py` (`w = 3` tests):**
14. `test_number_of_banks_override_reaches_gas_dna_view`: spies on `_build_gas_dna_view` (via `monkeypatch`), runs `diagnose()` with undecodable VIN (`_build_fallback_vin_dna` -> 1 bank) and `overrides={"number_of_banks": 2}` plus bank-2 OBD fields, asserts `seen["gas"].number_of_banks == 2`. Kills mutant omitting the `overrides.get("number_of_banks")` block in `apps/wired/wired/composition.py::_diagnose`.
15. `test_number_of_banks_override_wins_over_partial_decode_and_echoes`: spies on `_build_gas_dna_view`, runs `diagnose()` with PARTIAL VIN `WVWZZZ1KZ6W000001` and `overrides={"number_of_banks": 2}`, asserts `seen["gas"].number_of_banks == 2` and `override_number_of_banks == 2` in `user_input_echo_audit`. Kills mutant placing the override only in `except VINDecodeError:` instead of after the decode block.
16. `test_without_number_of_banks_override_fallback_stays_one`: spies on `_build_gas_dna_view`, runs `diagnose()` with undecodable VIN and no `number_of_banks` override, asserts `seen["gas"].number_of_banks == 1`. Kills mutant mutating `_build_fallback_vin_dna` `"number_of_banks"` from `1` to `2`.

**Expected test counts:** `n = 16`, `u = 13`, `w = 3` (`P1 + u = 130 passed`, `P2 + w = 198 passed`).

### Rules/gates added — populations, false pass/fail, step interactions

| Rule / Gate | Checked on (now) | Runs over (build stage & command) | False pass | False fail | Step ordering effect |
|---|---|---|---|---|---|
| R1 basic-mode PID $13 UI guard | `apps/ui/app.py` lines 319–385 (manual read + `WME01MC01XH072806`, `VF7SA5FR8AW511081` decode checks) | `apps/ui` AppTest in `test_t_aud_260_pid13_basic_mode.py` via `$PY -m pytest -p no:cacheprovider -q tests/test_t_aud_260_pid13_basic_mode.py` | Only checking `session_state` without rendering widgets | `AppTest` timeout or unexpected VIN decode error on test VIN | Must render before `# FALLBACK ATTR & GATES DETERMINATION` or gate computation uses stale `False` |
| R2 `derive_pid13_o2_gates` + HIGH-decode precedence | `apps/ui/ui_payload.py` lines 1005–1321 | 7 parametrized rule cases + 2 payload tests via `$PY -m pytest -p no:cacheprovider -q tests/test_t_aud_260_pid13_basic_mode.py` and full `apps/ui` suite | Testing only `derive_pid13_o2_gates` without `build_diagnose_payload` | Passing `vin_confidence="HIGH"` without `use_decoded_dna=True` | `derive_pid13_o2_gates` affects both `app.py` visibility and `build_diagnose_payload`, so `test_ui` + `test_t_aud_4o` run after it |
| R3 `overrides["number_of_banks"]` -> `vin_dna["number_of_banks"]` | `apps/wired/wired/composition.py` lines 190–201, 533 | `apps/wired/tests/test_t_aud_260_bank_override.py` + full `apps/wired` suite (`$PY -m pytest -p no:cacheprovider -q`) | Checking `obd["number_of_banks"]` alone without spying on `GasLabDnaView` | Passing `bool` `True` as `1` if `isinstance(..., bool)` were not excluded | Applied before `_incomplete_input`, `_run_gaslab`, `_run_obdlab` so all labs and echo audit see the overridden state |
| Ruff + py_compile + pyright gates | Baseline clean on target files | `ruff.exe check --no-cache` on all touched `.py` files + `$PY -m py_compile` + `pyright` | Running ruff without `--no-cache` or omitting `test_t_aud_260_bank_override.py` | Pre-existing warnings outside touched files if scope widened | Run after all edits and mutant restorations |

### Build-stage commands and paths written
1. Red gate (after writing tests, before production edits):
   - `Push-Location apps/ui; & C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_t_aud_260_pid13_basic_mode.py` (writes nothing)
   - `Push-Location apps/wired; & C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_t_aud_260_bank_override.py` (writes nothing)
2. Production edits to `apps/ui/ui_payload.py`, `apps/ui/app.py`, `apps/wired/wired/composition.py`.
3. Mutant verification (temporarily mutate each target line, run scoped pytest, restore immediately).
4. Verification steps 1–4 from task `### Verification ###`:
   - Step 1: `apps/ui/tests/test_t_aud_260_pid13_basic_mode.py` + `apps/wired/tests/test_t_aud_260_bank_override.py` -> `16 passed`
   - Step 2: `apps/ui` suite -> `130 passed`
   - Step 3: `apps/wired` suite -> `198 passed`
   - Step 4: `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache` on `apps/ui/app.py`, `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py`, `apps/ui/tests/test_t_aud_260_pid13_basic_mode.py`, `apps/wired/tests/test_t_aud_260_bank_override.py` -> `All checks passed!`, plus `git status --porcelain`.
5. Finish line: update `apps/wired/audit_tasks/progress_notes/T-AUD-260.md` and create `apps/wired/audit_tasks/results/RESULT_T-AUD-260.md`.

## Build stage notes (C1–C5 applied)

- **C1 (one gate source):** `derive_pid13_o2_gates(widgets)` reads only the four `pid13_*` keys via `PID13_SENSOR_KEYS` (no HIGH check, no literal `widgets.get("pid13_...")` strings so `apps/ui/tests/test_ui.py::test_field_help_coverage` remains satisfied). `apps/ui/app.py` calls `derive_pid13_o2_gates(pid13_values)` in the basic-mode `else:` branch of `# FALLBACK ATTR & GATES DETERMINATION`. `build_diagnose_payload` continues reading `active_number_of_banks` and `active_downstream_o2_present` at all gate sites and adds `overrides["number_of_banks"] = int(widgets.get("active_number_of_banks") or 1)` only when `not is_high_decode` and any `pid13_*` box is truthy.
- **C2–C5:** Implemented in `apps/ui/tests/test_t_aud_260_pid13_basic_mode.py` (`u = 13`), `apps/wired/tests/test_t_aud_260_bank_override.py` (`w = 3`), and two-invocation Step 1 verification.
- In `test_number_of_banks_override_wins_over_partial_decode_and_echoes`, the PARTIAL VIN `WVWZZZ1KZ6W000001` decodes `upstream_o2_type = WIDEBAND_AFR`, so both base and overridden `diagnose()` calls include `overrides.upstream_o2_type = "NARROWBAND"` (matching basic-mode `build_diagnose_payload` per `T-AUD-4o`) alongside the narrowband `OBD` reading.

## Red gate (before production edits)

- `apps/ui`: `ERROR tests/test_t_aud_260_pid13_basic_mode.py` (`ImportError: cannot import name 'PID13_SENSOR_KEYS' from 'ui_payload'`)
- `apps/wired`: `2 failed, 1 passed` (`FAILED test_number_of_banks_override_reaches_gas_dna_view` and `FAILED test_number_of_banks_override_wins_over_partial_decode_and_echoes`, both `AssertionError: assert 1 == 2`)

## Mutant checks (after final code edit)

1. `M1_case1_default_banks_2` (`apps/ui/ui_payload.py` default `return (2, False)`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets0-expected0] | 1 failed, 6 passed in 0.27s`
2. `M2_case2_b1s1_sets_bank2` (`apps/ui/ui_payload.py` `b1s1 or b2s1 or b2s2`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets1-expected1] | 1 failed, 6 passed in 0.28s`
3. `M3_case3_omit_b1s2_downstream` (`apps/ui/ui_payload.py` `bool(b2s2)`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets2-expected2] | 1 failed, 6 passed in 0.30s`
4. `M4_case4_omit_b2s1_bank2` (`apps/ui/ui_payload.py` `2 if b2s2 else 1`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets3-expected3] | 1 failed, 6 passed in 0.31s`
5. `M5_case5_omit_b2s2_bank2` (`apps/ui/ui_payload.py` `2 if b2s1 else 1`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets4-expected4] | 1 failed, 6 passed in 0.27s`
6. `M6_case6_xor_b2` (`apps/ui/ui_payload.py` `b2s1 != b2s2`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets5-expected5] | 2 failed, 5 passed in 0.28s`
7. `M7_case7_b1s1_blocks_bank2` (`apps/ui/ui_payload.py` `(b2s1 or b2s2) and not b1s1`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_derive_pid13_o2_gates_cases[widgets6-expected6] | 1 failed, 6 passed in 0.31s`
8. `M8_tooltip_missing_fragment` (`apps/ui/ui_payload.py` altered `FIELD_HELP["pid13_o2_present"]` explanation): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_pid13_field_help_tooltip | 1 failed in 0.36s`
9. `M9_app_ignores_pid13_gates` (`apps/ui/app.py` hardcoded `(1, False)`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_apptest_basic_mode_pid13_renders_and_gates_fields | 1 failed in 1.85s`
10. `M10_app_shows_pid13_on_high` (`apps/ui/app.py` `if True:`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_apptest_high_decode_hides_pid13_boxes | 1 failed in 2.09s`
11. `M11_payload_unconditional_override` (`apps/ui/ui_payload.py` unconditional `overrides["number_of_banks"]`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_payload_pid13_unticked_preserves_basic_defaults | 1 failed in 0.25s`
12. `M12_payload_omit_override` (`apps/ui/ui_payload.py` `pass` in `any(...)` block): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_payload_pid13_ticked_sends_banks_and_override | 1 failed in 0.28s`
13. `M13_payload_high_allows_override` (`apps/ui/ui_payload.py` moved `overrides["number_of_banks"]` outside `else:`): `rc=1 | FAILED tests/test_t_aud_260_pid13_basic_mode.py::test_payload_high_decode_ignores_pid13_boxes | 1 failed in 0.27s`
14. `M14_wired_omit_override` (`apps/wired/wired/composition.py` `pass` instead of `nb_override`): `rc=1 | FAILED tests/test_t_aud_260_bank_override.py::test_number_of_banks_override_reaches_gas_dna_view | 1 failed in 0.96s`
15. `M15_wired_override_only_in_except` (`apps/wired/wired/composition.py` disabled post-decode `nb_override` on PARTIAL decode): `rc=1 | FAILED tests/test_t_aud_260_bank_override.py::test_number_of_banks_override_wins_over_partial_decode_and_echoes | 1 failed in 1.03s`
16. `M16_wired_fallback_banks_2` (`apps/wired/wired/composition.py` `_build_fallback_vin_dna` `"number_of_banks": 2`): `rc=1 | FAILED tests/test_t_aud_260_bank_override.py::test_without_number_of_banks_override_fallback_stays_one | 1 failed in 0.89s`

## VERIFICATION GATE

- Step 1 (C5 two invocations): PASS — `apps/ui` `13 passed`; `apps/wired` `3 passed` (`n = 16`).
- Step 2 (`apps/ui` suite): PASS — `130 passed in 13.07s` (`P1 + u = 117 + 13 = 130`).
- Step 3 (`apps/wired` suite): PASS — `198 passed in 11.17s` (`P2 + w = 195 + 3 = 198`).
- Step 4 (`ruff check --no-cache` + `git status --porcelain`): PASS — `All checks passed!` (including `apps/wired/tests/test_t_aud_260_bank_override.py`); status lists only `### Files to touch ###` plus Cowork's modified task file.
- Additional gates: `py_compile` exit 0 on all 5 Python files; `ruff --select S` exit 0 on `ui_payload.py` and `composition.py`; `pyright` 0 errors on `ui_payload.py` and both new test files; deployed-layout import sanity `OK`; anti-orphan grep confirmed every new symbol (`PID13_SENSOR_KEYS`, `derive_pid13_o2_gates`, `pid13_o2_present`) is read in `apps/ui/app.py` / `apps/ui/ui_payload.py` and `overrides["number_of_banks"]` is read in `apps/wired/wired/composition.py::_diagnose` -> `vin_dna["number_of_banks"]` -> `_build_gas_dna_view` -> `GasLabDnaView.number_of_banks`.

## CODE REVIEW

- **Scope:** Every diff line in `apps/ui/app.py`, `apps/ui/ui_payload.py`, and `apps/wired/wired/composition.py` traces directly to R1–R3 and C1–C5. No out-of-scope lab or ledger files modified.
- **Contracts:** `apps/wired/wired/composition.py` carries inline `# consumer: GASLab DNA view number_of_banks (_build_gas_dna_view)` beside the `vin_dna["number_of_banks"]` override.
- **Boundaries & craft:** `derive_pid13_o2_gates` is pure and reads `PID13_SENSOR_KEYS` uniformly without duplicating keys; HIGH-decode precedence stays intact in both `app.py` and `build_diagnose_payload`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-08T11:30:18Z | 2026-12-08T11:32:24Z | 2 | ABSENT |
| implement | 2026-12-08T11:35:16Z | 2026-12-08T11:40:48Z | 5.5 | ABSENT |
