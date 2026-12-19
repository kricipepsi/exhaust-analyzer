# T-AUD-858 progress note

## Baseline

Worktree: `C:\4DApp\.agy\T-AUD-858` (agy lane; lane rules override branch name and forbid git commit/push/switch/checkout).
- `git status --porcelain` -> empty (clean tree)
- `git branch --show-current` -> `agy/T-AUD-858` (expected per lane rules)
- `git rev-parse --short HEAD` -> `508e0b41` (`BASE`)
- Preconditions: all 7 files present (`checked`, no `MISSING` line).
- Worktree import sanity (`PYTHONPATH="$PWD/labs/vinlab;$PWD/apps/wired;$PWD/apps/ui"`, `PYTHONDONTWRITEBYTECODE=1`):
  - `vinlab.__file__` -> `C:\4DApp\.agy\T-AUD-858\labs\vinlab\vinlab\__init__.py`
  - `wired.__file__` -> `C:\4DApp\.agy\T-AUD-858\apps\wired\wired\__init__.py`
  - `ui_payload.__file__` -> `C:\4DApp\.agy\T-AUD-858\apps\ui\ui_payload.py`

Verification on `BASE` (`508e0b41`, `PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH` set to worktree, no `-I`):
- Step 1: `labs/vinlab/tests/unit/test_t_aud_858_unknown_year_basic_mode.py` -> absent (`False`).
- Step 2 (`$PY -B audit/logic_20261213/probes/T-AUD-678/D1.py`):
  `REPRO D1 WDD1770441J098476 model_year=None euro=None resolved_horizon=HORIZON_LEGACY vs expected not HORIZON_LEGACY (CHARTER B2: no silent downgrade to LEGACY for a modern VIN with model_year=None)`
- Step 3 (`labs/vinlab` pytest): `448 passed, 8 skipped in 9.64s`
- Step 4 (`apps/wired` pytest): `327 passed in 71.26s (0:01:11)`
- Step 5 (`apps/ui` pytest): `171 passed in 26.04s`
- Step 6 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 122/274 passed (44.53%)`
- Step 7 (`git status --porcelain`): empty.

## Readiness

(a) Starting state matches the task: clean tree, branch `agy/T-AUD-858` (expected per agy lane rules), `BASE` `508e0b41`, all preconditions present, and every BASE Verification count matches authoring (`D1` `REPRO`, vinlab `448 passed, 8 skipped`, wired `327 passed`, ui `171 passed`, v7 `122/274`).
(b) The new test is not written yet (plan gate). Verified on `BASE`: `WDD1770441J098476` decodes with `model_year=None, resolved_horizon=HORIZON_LEGACY, upstream_o2_type=NARROWBAND` (intended red for (a) and PORT_INJECTION half of (b)), and `VF7SA5FR80W511081` (year-less GDI) decodes with `model_year=None, fuel=GDI, upstream_o2_type=NARROWBAND` via the `else 2000` fallback (intended red for GDI half of (b)).
(c) Independently derived expected values match the task and tests: under R1/R2 any VIN with `_resolve_year() -> (None, _)` (passthrough `vin[9] in {'0','U','Z'}` or `_TYPE_CODE_WMIS` with `vin[3:9].isdigit()`) raises `YearOutOfScopeError` before engine/vref lookup; 2005 in-scope VIN `WDBSK74F75F093354` (or `JHMAP11305S202318`) decodes `model_year=2005, resolved_horizon=HORIZON_ADAPTIVE`.
(d) One spec defect, classified `soft` at the plan gate and recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-858.blocker.json` (validated `OK`): `audit/logic_20261213/probes/T-AUD-678/D1.py:13` calls `vinlab.decode(VIN)` with no `try/except YearOutOfScopeError`, so under R2 unmodified `D1.py` raises an unhandled `YearOutOfScopeError` (exit 1, nothing on stdout) instead of printing `NOREPRO`, while `D1.py` is not in `### Files to touch ###`. Cowork can rule on this in `corrections/` during plan review.
(e) Teach-back: reject VINs whose decoded `model_year` is `None` in `labs/vinlab/vinlab/decoder.py` by raising `YearOutOfScopeError` (routing them to basic mode in UI and fallback DNA in wired), delete the now-unreachable `else 2000` and `else Horizon.LEGACY` fallbacks, update the no-model-year line in `labs/vinlab/wiki/10_decode_scope_rules.md`, and re-pin affected year-less unit tests. Decisive checks: NEW tests (a) and (b) fail on `BASE` and pass after R2, `D3.py` moves from `REPRO` to `NOREPRO`, `D1.py` stops reproducing (pending Cowork ruling on `D1.py`'s unhandled exception vs `NOREPRO` wording), and all three pytest suites pass with zero failures.

## Assumptions worked past

- **Wiki scope (`10_decode_scope_rules.md`):** `### Files to touch ###` restricts edits in `labs/vinlab/wiki/10_decode_scope_rules.md` to `the no-model-year line only` (line 224: `no model year  → HORIZON_LEGACY`). Note that §10.5 (lines 147–149) and §10.6 (lines 153–170) still describe unknown years as passthrough/allowed; we leave §10.5–§10.6 untouched unless Cowork expands the wiki scope in `corrections/`.
- **Probe `D1.py` (soft finding in `T-AUD-858.blocker.json`):** `D1.py` is not in `### Files to touch ###` and `writing-4dapp-python-code` forbids editing an audit probe. Plan leaves `D1.py` untouched and asks Cowork in plan review to choose between (1) authorising a 3-line `try/except YearOutOfScopeError` in `D1.py` so it prints `NOREPRO` and exits 1, or (2) accepting `D1.py` exiting non-zero with `YearOutOfScopeError` as satisfying Verification step 2.
- **Unreachable `model_year is None` sites in `decoder.py`:** After raising `YearOutOfScopeError` when `model_year is None` at lines 612–613, lines 618–619 (`if model_year is None: conf_flags.append("model_year_unknown")`) and the `model_year is not None` guard in `elif model_year is not None and not (int(db_row["my_start"]) <= model_year <= int(db_row["my_end"]))` (line 642) become always-false/always-true. Lines 418 and 459 (`downstream_o2_present=(model_year is not None and model_year >= 1996)`) are explicitly out of scope (T-AUD-678 D2) and left untouched.
- **Lane overrides (`T-AUD-858.go.txt`):** Run commands from worktree `C:\4DApp\.agy\T-AUD-858` with `PYTHONPATH="$PWD/labs/vinlab;$PWD/apps/wired;$PWD/apps/ui"` and no `-I`; do not run `git commit/push/switch/checkout` (Cowork promotes commits on `audit-T-AUD-fixes-20261211`).

## Plan

### Approach

1. **R2 — `labs/vinlab/vinlab/decoder.py`:**
   - **H2 year scope gate (`decode_vin_payload`, lines 611–613):**
     ```python
     # H2: year within supported scope — unknown year is not known to be in 1990-2010 (T-AUD-858)
     if model_year is None:
         raise YearOutOfScopeError(
             f"Model year unknown; supported scope is {_YEAR_MIN}-{_YEAR_MAX}"
         )
     if not _YEAR_MIN <= model_year <= _YEAR_MAX:
         raise YearOutOfScopeError(f"Year out of supported scope {_YEAR_MIN}-{_YEAR_MAX}")
     ```
     Signature and return type of `decode_vin_payload(self, raw_vin: str, *, pre_clean: bool = True) -> VinDNA` are unchanged; raised exception is `YearOutOfScopeError` (subclass of `VINDecodeError`).
   - **Delete unreachable fallbacks (R2):**
     - `_apply_vref_techmask` (line 327): narrow parameter annotation `model_year: int | None` -> `model_year: int` so passing `model_year` directly to `derive_upstream_o2_type(year: int, ...)` is pyright-clean. (Verified via grep: only called from `decode_vin_payload` at line 686; no test calls `_apply_vref_techmask` directly.)
     - Lines 414 and 456: replace `model_year if model_year is not None else 2000,` with `model_year,`.
     - Line 727: replace `horizon = _year_to_horizon(model_year) if model_year is not None else Horizon.LEGACY` with `horizon = _year_to_horizon(model_year)` and update the inline comment (`# wiki: labs/vinlab/wiki/10_decode_scope_rules.md §10.8 — era from the model year (T-AUD-858)`).
     - Line 27: remove now-unused `Horizon` import (only used at line 727; `ruff check` F401 otherwise fails).
     - Lines 618–619: remove unreachable `if model_year is None: conf_flags.append("model_year_unknown")` (and simplify `elif model_year is not None and not (...)` at line 642 -> `elif not (...)` so pyright does not flag redundant narrowing; leave lines 418 and 459 `downstream_o2_present` untouched per Out of scope).
   - **Boundary cases checked:**
     - `vin[9] in {'0', 'U', 'Z'}` (`_YEAR_PASSTHROUGH`) -> `_resolve_year` returns `(None, None)` -> raises `YearOutOfScopeError`.
     - `vin[:3] in _TYPE_CODE_WMIS` and `vin[3:9].isdigit()` -> `_resolve_year` returns `(None, None)` -> raises `YearOutOfScopeError`.
     - `vin` length != 17 -> still raises `ChassisNumberError` before year resolution.
     - Invalid chars / bad checksum / unknown WMI -> still raise `VINDecodeError` before year resolution.
     - Known year < 1990 or > 2010 -> still raises `YearOutOfScopeError("Year out of supported scope 1990-2010")`.
     - Known year in `[1990, 2010]` (e.g. `1990`, `2000`, `2001`, `2005`, `2010`) -> unchanged decode and horizon.
     - `VinDNA.model_year` remains `int | None = None` on the Pydantic model so `from_json()` / `_build_fallback_vin_dna` / `test_models.py` / `test_vindna_from_json.py` stay valid.

2. **R2 — `labs/vinlab/wiki/10_decode_scope_rules.md` (line 224 only):**
   - Replace:
     `no model year  → HORIZON_LEGACY                       # decoder.py`
   - With:
     `no model year  → basic mode (YearOutOfScopeError; T-AUD-858)  # decoder.py`

3. **R4 — NEW `labs/vinlab/tests/unit/test_t_aud_858_unknown_year_basic_mode.py`:**
   - (a) `test_unknown_year_type_code_vin_raises_year_out_of_scope`: `vinlab.decode("WDD1770441J098476")` raises `YearOutOfScopeError` with message naming unknown year (matches `unknown`, case-insensitive). Fails on `BASE` (returns `HORIZON_LEGACY`).
   - (b) `test_unknown_year_port_and_gdi_raise_without_o2_derivation` (parametrized over `WVWZZZ1KZ0P012480` [PORT_INJECTION, pos[9]=`0`, no vref `o2_type` hint] and `VF7SA5FR80W511081` [GDI, pos[9]=`0`, no vref `o2_type` hint]): monkeypatches `vinlab.decoder.derive_upstream_o2_type` to fail if called, asserts `vinlab.decode(vin)` raises `YearOutOfScopeError` and `derive_upstream_o2_type` is never called. Both fail on `BASE` (both call `derive_upstream_o2_type(2000, ...)` and return `NARROWBAND`).
   - (c) `test_in_scope_2005_vin_decodes_with_horizon`: `vinlab.decode("WDBSK74F75F093354")` returns `model_year == 2005`, `resolved_horizon == Horizon.ADAPTIVE`. Passes on `BASE` and after R2.
   - Total: `4 passed` (3 test functions, (b) parametrized ×2).

4. **R4 — NEW `audit/logic_20261213/probes/T-AUD-678/D3.py`:**
   - Modelled on `D1.py` (`sys.path.insert(0, "labs/vinlab")`, `import vinlab`).
   - Tests the two year-less VINs with no vref `o2_type` hint: `WVWZZZ1KZ0P012480` (PORT_INJECTION) and `VF7SA5FR80W511081` (GDI).
   - Catches `vinlab.YearOutOfScopeError`: if a VIN decodes with `model_year is None` and an `upstream_o2_type`, prints `REPRO D3 <vin> model_year=None fuel=... upstream_o2_type=...` and exits `0`; if all raise `YearOutOfScopeError` (no year-less VIN gets an O2 type), prints `NOREPRO D3 ...` and exits `1`.
   - Verified behaviour: prints `REPRO D3 ...` (exit 0) on `BASE`, `NOREPRO D3 ...` (exit 1) after R2.

### R3 Plan scope — full inventory from BASE run (in-memory R2 simulation)

Executed R2 in memory (no file written) across all three suites and `v7/run_suite.py`:
- **`apps/ui` (`171 passed, 0 failed`):** **0** tests decode a year-less VIN (`YEARLESS_TEST_COUNT=0`). No edits needed in `apps/ui/tests/`.
- **`apps/wired` (`327 passed, 0 failed`):** **11** tests decode year-less VINs (`WDD1690321J749046`, `WDD1770441J098476` via v7 corpus loader):
  - `tests/test_t_aud_1022_era2_012_not_aborted.py::test_era2_012_ect_floor_not_aborted_and_routes_sensor_fault`
  - `tests/test_t_coma_11_reported_confidence.py::test_corpus_case_reports_its_own_score[CASE-013-CF-001-1.0]` and `[CASE-016-CF-001-1.0]`
  - `tests/test_t_coma_1_non_starter_family_gate.py::test_non_starter_dtc_rule_wins`
  - `tests/test_t_coma_2_non_starter_without_gas.py::test_non_starter_without_gas_keeps_the_dtc_rule`
  - `tests/test_t_coma_3a_crank_sync_no_start.py::test_case_040_names_ns005`
  - `tests/test_t_coma_3b_cranking_gas.py::test_case_007_no_fuel_names_ns001`, `test_component_dtc_outranks_lean_chemistry`, `test_real_003_flooded_names_ns002`
  - `tests/test_t_coma_6_firing_predicate.py::test_thin_evidence_on_other_gas_is_unchanged[YAML-PDF_4G_05]`
  - `v7/tests/test_t_aud_1018_viable_cases_pass_gates.py::test_viable_v7_cases_pass_stage_a_gates`
  All 327 pass unchanged. No edits needed in `apps/wired/tests/`.
- **What `diagnose()` in `apps/wired/wired/composition.py` does with a year-less VIN after R2:**
  - On `BASE`, `diagnose({"vin": "WDD1770441J098476", ...})` decoded `VinDNA` with `vin_confidence="PARTIAL"`, `resolved_horizon="HORIZON_LEGACY"`, `model_year=None`.
  - After R2, `decode_vin(vin)` / `build_vehicle_dna(vin, triage)` raises `YearOutOfScopeError`, which is caught by `except VINDecodeError:` (`apps/wired/wired/composition.py:195`). `diagnose()` then builds `_build_fallback_vin_dna(vin)` (`composition.py:863-886`) and `_symptom_without_vin(triage)` (`composition.py:317-328`), yielding `vin_confidence="NONE"`, `resolved_horizon="HORIZON_MODERN"` (from fallback `euro_emission_category="EURO_6"`), `model_year=None`, `fuel_delivery_type="PORT_INJECTION"`, `upstream_o2_type="NARROWBAND_0_TO_1V"`, `downstream_trim_role="NONE"`, `egr_equipped=False`, `has_catalyst=True`, `cylinder_count=4`, `number_of_banks=1`, `engine_displacement_liters=2.0`, `air_metering_strategy="MAP_ONLY_SPEED_DENSITY"`. This is identical to any out-of-era (post-2010) VIN.
  - Simulated `v7/run_suite.py` impact (27 year-less corpus cases: 17 `WDD1690321J749046` + 10 `WDD1770441J098476`): `Accuracy Cases: 122/274 passed (44.53%)` -> `120/274 passed (43.80%)` (reported only per R5, never tuned).
- **`labs/vinlab` (`30 failed, 418 passed, 8 skipped` under in-memory R2; 31 tests hit year-less VINs across 8 files):**

| File | Failing / hit test(s) | Count | Planned R3 change |
|---|---|---:|---|
| `test_euro_unknown_horizon.py` | `test_no_year_no_row_stays_legacy_with_flag` (`JMZBA145201537959`), `test_no_year_euro5_row_gives_modern` (`JTDJG18C40N041061`) | 2 fail | Re-pin both to `pytest.raises(YearOutOfScopeError)` (renaming to `test_no_year_no_row_raises_year_out_of_scope` and `test_no_year_euro5_row_raises_year_out_of_scope` to match assertions; proves unknown year raises before vref/euro lookup). |
| `test_t_aud_861_unknown_year_partial.py` | `test_passthrough_year_is_partial` (`VBANE5350ZA123456`) | 1 fail | Re-pin to `pytest.raises(YearOutOfScopeError)` (keep `test_known_year_keeps_high` unchanged). |
| `test_type_code_year.py` | `test_type_code_vin_has_no_year` (8 `TYPE_CODE_VINS`), `test_type_code_vin_with_other_position_10_has_no_year` (`WDF44770323287218`) | 9 fail | Re-pin all 9 to assert BOTH `decoder._resolve_year(vin, {})[0] is None` (preserving the T-VINA-2/T-VINA-17 type-code guard) AND `pytest.raises(YearOutOfScopeError)` on `decode_vin_payload(vin)`. |
| `test_decoder.py` | `TestYearPassthrough::test_passthrough_year_vins_decode` (3 VINs: `JTDKGNEC50N036354`, `ZFA35600006N64200`, `WF0UXXGAJU3C20388`) | 3 fail | Re-pin all 3 to assert `decoder._resolve_year(vin, {})[0] is None` AND `pytest.raises(YearOutOfScopeError)` on `decode_vin_payload(vin)` (keep `test_standard_vin_still_resolves_year` unchanged). |
| `test_decoder.py` | `TestEuropeanChecksumBypass::test_european_vin_bypasses_checksum[WDD1690321J749046-Mercedes-Benz-None]` | 1 fail | Replace year-less `WDD1690321J749046` in `EU_VINS` with real year-coded German VIN `W0L0TGF672B013571` (`Opel`, `2002`, `country=GERMANY`, `vin[8]='7'` in `1-9X`, NHTSA modulo-11 fails -> genuinely exercises European checksum bypass). |
| `test_decoder.py` | `TestPreCleanAndChassisNumberError::test_io_vin_not_blocked_by_invalid_chars[SJNFAAJ1OU1002472]` | 0 fail (1 hit) | Already passes (`YearOutOfScopeError` subclasses `VINDecodeError`, message has no `"invalid characters"`). No edit. |
| `test_h1_diesel_map_rows.py` | `test_diesel_vin_rejected_by_h1[JT111GJ9000023441]` | 1 fail | `JT111GJ9000023441` has `vin[9]='0'`, so H2 now raises `YearOutOfScopeError` before H1 runs. Replace with real in-scope diesel VIN `4USFE43527LY77280` (2007 BMW `306D3`, verified to raise `VINDecodeError: Fuel type out of scope`), preserving the real-VIN H1 guard. |
| `test_sensor_unknown.py` | `test_real_vin_on_a_zero_zero_row_has_a_sensor[JTDDR38T200058392]` | 1 fail | `JTDDR38T200058392` has `vin[9]='0'`. Replace with real in-scope 0/0-row VIN `JF1BP9LKB4G011913` (2004 Subaru `EJ25`, `has_maf=0, has_map=0` in `vref.db`, decodes `DUAL_MAF_MAP_CROSSCHECK`). |
| `test_vref_banks_induction.py` | `test_real_vin_takes_the_tecdoc_count[JSAFTD62V00115689-6-2]` | 1 fail | `JSAFTD62V00115689` has `vin[9]='0'` (no year-coded `JSA` VIN exists in `labs/vinlab`). Replace with real in-scope blank-map V6 VIN `SAJAF51S73YD29577` (2003 Jaguar `YB`, map `cylinder_count=''`, `vref.db` `cylinder_count=6, is_v_engine=1` -> `6, 2`). |
| `test_wmi_brands.py` | `test_real_vin_decodes_true_make` (`WDB`, `JSA`, `JTM`, `5TD`, `3N1` — 5 year-less VINs) | 5 fail | Keep `decode_vin_payload(vin).make == make` for the 11 year-coded VINs; for the 5 year-less VINs (`JSA`, `5TD`, `3N1` have no year-coded real VINs in `labs/vinlab`), assert `decoder._resolve_wmi(vin)["brand"] == make` and `pytest.raises(YearOutOfScopeError)` on `decode_vin_payload(vin)`. |
| `test_wmi_brands.py` | `test_engine_resolved_not_below_base` (`JN1`, `JSA`, `JTE`, `JTM`, `VF8`, `WDB` — 6 WMIs) | 6 fail | Re-pin `DECODED` and `RESOLVED_FLOOR` to the post-R2 year-coded counts (`JN1: 1/1`, `JSA: 0/0`, `JTE: 1/1`, `JTM: 1/1`, `VF8: 4/4`, `WDB: 2/2`; `KMH: 40/40`, `KNE: 13/13`, `SAX: 9/9` unchanged), preserving the engine-resolution floor for every decoded VIN. |

Net `labs/vinlab` test count after R3 + R4: `448 + 4 = 452 passed, 8 skipped` (no cases deleted; 4 new cases added in `test_t_aud_858_unknown_year_basic_mode.py`).

### Choices the task leaves open

- **C1 Error message wording for unknown year:** Taken: `f"Model year unknown; supported scope is {_YEAR_MIN}-{_YEAR_MAX}"` (separate `if model_year is None:` before `if not _YEAR_MIN <= model_year <= _YEAR_MAX:`). Preserves the exact existing message for out-of-range years (`test_year_scope.py` matches `"1990-2010"`) and clearly names the unknown year as R2 requires. Rejected: merging into one `if model_year is None or not ...` with one combined message (would change the message for out-of-range years).
- **C2 Unreachable `model_year_unknown` flag (`decoder.py:618-619`) and `model_year is not None` at line 642:** Taken: remove lines 618–619 and simplify line 642 (`elif not (...)`) while narrowing `_apply_vref_techmask`'s `model_year` param to `int` (lines 418 and 459 `downstream_o2_present` left untouched per Out of scope). Rejected: keeping dead code at lines 618–619 (unreachable after line 613).
- **C3 Re-pin vs delete for `test_euro_unknown_horizon.py` and `test_t_aud_861_unknown_year_partial.py`:** Taken: re-pin to `pytest.raises(YearOutOfScopeError)` (keeps regression coverage that euro5 rows and passthrough `Z` do not bypass H2). Rejected: deleting those cases (would lose coverage of the `euro5`-with-no-year interaction).
- **C4 Replacement VINs for incidental year-less VINs (`test_decoder.py`, `test_h1_diesel_map_rows.py`, `test_sensor_unknown.py`, `test_vref_banks_induction.py`, `test_wmi_brands.py`):** Taken: real in-scope VINs already in `labs/vinlab` (`W0L0TGF672B013571`, `4USFE43527LY77280`, `JF1BP9LKB4G011913`, `SAJAF51S73YD29577`) and `_resolve_wmi` + `YearOutOfScopeError` for the 5 year-less WMIs in `test_wmi_brands.py`. Rejected: fabricating synthetic VINs when real repo VINs exercise the exact same code path, or weakening assertions.
- **C5 `D1.py` probe defect (`T-AUD-858.blocker.json`):** Taken: leave `D1.py` untouched in plan and request Cowork ruling in `corrections/` (either authorise adding `except YearOutOfScopeError` to `D1.py`, or accept `YearOutOfScopeError` exit as Step 2 pass). Rejected: editing `D1.py` without authorisation.
- **C6 `10_decode_scope_rules.md` §10.5–§10.6:** Taken: edit only line 224 (`no model year  → HORIZON_LEGACY`) per `### Files to touch ###`. Rejected: editing §10.5–§10.6 without scope authorisation.

### Gate population, false pass, false fail

- **Rule added:** `if model_year is None: raise YearOutOfScopeError(...)` in `RobustVINDecoder.decode_vin_payload` (H2 year scope gate).
- **Population checked on:**
  - `labs/vinlab` full suite (`448 passed, 8 skipped`): 31 test items hit `model_year is None` (30 fail without R3 re-pins, 1 passes).
  - `apps/wired` full suite (`327 passed`): 11 test items hit `model_year is None` (0 fail).
  - `apps/ui` full suite (`171 passed`): 0 test items hit `model_year is None`.
  - `apps/wired/v7/run_suite.py` (274 accuracy cases): 27 corpus cases have year-less VINs (`WDD1690321J749046`, `WDD1770441J098476`); accuracy shifts `122/274` -> `120/274`.
  - Command: in-memory monkeypatch of `RobustVINDecoder.decode_vin_payload` over Verification steps 3–6.
- **Population it will run over:** Every 17-char VIN passing checksum and WMI lookup in `vinlab.decode()` / `RobustVINDecoder.decode_vin_payload()`, `wired.composition.decode_vehicle()`, `wired.composition.diagnose()`, and `apps/ui/app.py`. Verified by Verification steps 1–6.
- **False pass (gate fails to reject a year-less VIN):** A VIN whose position 10 is a digit/letter from the year alphabet (not in `_YEAR_PASSTHROUGH` and not a digit-form `_TYPE_CODE_WMIS`), so `_resolve_year` returns an integer year even though the maker used position 10 as a non-year marker (e.g. a non-listed European maker using `1` as a constant). Unchanged from `BASE` (`_YEAR_PASSTHROUGH` and `_TYPE_CODE_WMIS` are not modified by this row).
- **False fail (gate sends an in-era 1990–2010 petrol car to basic mode):** Any real 1990–2010 petrol car whose VIN uses a passthrough character (`0`, `U`, `Z`) at position 10 (e.g. JDM/EU Suzuki `JSA`, Fiat, some Toyota/Nissan/Ford Europe) or a digit-form Mercedes/smart type code (`WDB`/`WDD`/`WDF`/`VSA`). Intended by R1: because the year cannot be decoded from the VIN, the car is not known to be in 1990–2010 and must be diagnosed in basic mode rather than with a guessed era/O2 type.
- **Steps that change what later steps run against:** Raising `YearOutOfScopeError` at step 3 of `decode_vin_payload` short-circuits steps 4–6 (`_resolve_engine`, H1 diesel guard, `vref.db` lookup, `derive_upstream_o2_type`, horizon derivation). In `apps/wired/wired/composition.py::diagnose()`, this shifts year-less VINs from decoded `VinDNA` (`PARTIAL`, `HORIZON_LEGACY`) to `_build_fallback_vin_dna` (`NONE`, `HORIZON_MODERN`), causing the -2 delta in `v7/run_suite.py` (`122/274` -> `120/274`) and requiring the R3 re-pin in `test_h1_diesel_map_rows.py`.

### Mutants (in memory after implementation; no file written)

- Revert R2 (`if model_year is None:` gate removed, returning to BASE `decode_vin_payload` via in-memory patch): NEW (a) (`WDD1770441J098476`) and both NEW (b) cases (`WVWZZZ1KZ0P012480`, `VF7SA5FR80W511081`) fail (`3 failed, 1 passed`).

### Commands and the paths they write

1. **Red gate (writes 2 new files):**
   - Create `labs/vinlab/tests/unit/test_t_aud_858_unknown_year_basic_mode.py` and `audit/logic_20261213/probes/T-AUD-678/D3.py`.
   - Run pytest on `test_t_aud_858_unknown_year_basic_mode.py` (expect `3 failed, 1 passed`: (a) and both (b) red, (c) green) and run `$PY -B audit/logic_20261213/probes/T-AUD-678/D3.py` (expect `REPRO D3 ...`, exit 0).
2. **R2 implementation (edits 2 files):**
   - Edit `labs/vinlab/vinlab/decoder.py` and `labs/vinlab/wiki/10_decode_scope_rules.md` (line 224 only).
   - (If Cowork authorises in `corrections/`: also add `except YearOutOfScopeError` to `audit/logic_20261213/probes/T-AUD-678/D1.py`.)
3. **R3 re-pins (edits 8 files in `labs/vinlab/tests/unit/`):**
   - Edit `test_euro_unknown_horizon.py`, `test_t_aud_861_unknown_year_partial.py`, `test_type_code_year.py`, `test_decoder.py`, `test_h1_diesel_map_rows.py`, `test_sensor_unknown.py`, `test_vref_banks_induction.py`, `test_wmi_brands.py`.
4. **Inner loop & static checks (writes nothing):**
   - `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on every touched `.py` file.
5. **Verification steps 1–7 + D3 probe + mutant check (writes nothing):**
   - Run Verification steps 1–7 (with worktree `PYTHONPATH`, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`, no `-I`), run `D3.py` (expect `NOREPRO D3 ...`, exit 1), and run in-memory R2 revert mutant (expect (a) and (b) fail).
   - Restore `labs/comlab/registry/docs/case_library.html` with `git restore` if touched.
6. **Closeout (writes 2 files; no git commit per agy lane rules):**
   - Update `apps/wired/audit_tasks/progress_notes/T-AUD-858.md` (`VERIFICATION GATE`, `CODE REVIEW`, `## Time`) and create `apps/wired/audit_tasks/results/RESULT_T-AUD-858.md` (skipping git branch/log paste per lane rules).

PLAN READY

## Plan corrections applied (`apps/wired/audit_tasks/corrections/T-AUD-858_plan_correction_1.md`)

- **C1 (`test_wmi_brands.py::test_engine_resolved_not_below_base`):** Kept `DECODED` and `RESOLVED_FLOOR` at exact BASE values. Caught `YearOutOfScopeError` before `VINDecodeError`; skipped known out-of-range years (`decoder._resolve_year(vin, wmi_rec)[0] is not None`), and for unknown-year VINs counted `decoded += 1` and resolved the engine with `decoder._resolve_engine(vin, wmi_rec["brand"], [])` (same call shape as `:74`, where `wmi_rec = decoder._resolve_wmi(vin)`). Recorded as an R3 re-pin; all 9 WMIs pass against BASE `DECODED` and `RESOLVED_FLOOR`.
- **C2 (`D1.py`):** Left `audit/logic_20261213/probes/T-AUD-678/D1.py` untouched. Step 2 after-state exits 1 with `vinlab.decoder.YearOutOfScopeError: Model year unknown; supported scope is 1990-2010` and no `REPRO` line; NOREPRO check is carried by NEW test (a) and `D3.py`.
- **C3 (`labs/vinlab/wiki/10_decode_scope_rules.md`):** Matched and replaced the no-model-year line at line 222 by text.

## VERIFICATION GATE

Verdict: **CLEAN**

- **Red gate on `BASE` (`508e0b41`, before R2 edit):**
  - `labs/vinlab` pytest `tests/unit/test_t_aud_858_unknown_year_basic_mode.py`: `3 failed, 1 passed in 0.45s` (exit 1) — (a) `WDD1770441J098476` did not raise `YearOutOfScopeError`; (b) `WVWZZZ1KZ0P012480` (PORT_INJECTION, no `db_row`) and `VF7SA5FR80W511081` (GDI, `db_row`) both called `derive_upstream_o2_type(2000, ...)`; (c) 2005 guard passed.
  - `audit/logic_20261213/probes/T-AUD-678/D3.py`: `REPRO D3 WVWZZZ1KZ0P012480 (PORT_INJECTION) model_year=None fuel=PORT_INJECTION upstream_o2_type=NARROWBAND; VF7SA5FR80W511081 (GDI) model_year=None fuel=GDI upstream_o2_type=NARROWBAND (year-less VIN received derived O2 type)` (exit 0).
- **Static checks on all 11 touched `.py` files:**
  - `py_compile`: exit 0.
  - `py -m ruff check`: `All checks passed!` (exit 0).
  - `py -m ruff check --select S` on non-test files (`decoder.py`, `D3.py`): `All checks passed!` (exit 0); on the 9 test files with `--ignore S101`: `All checks passed!` (exit 0).
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0).
- **Probe `D3.py` (after R2):**
  - `NOREPRO D3 checked 2 year-less VINs: all raised YearOutOfScopeError (no O2 type derived)` (exit 1).
- **Mutant check (in-memory revert of `labs/vinlab/vinlab/decoder.py` from `HEAD`):**
  - `test_t_aud_858_unknown_year_basic_mode.py`: `3 failed, 1 passed in 0.40s` (rc 1) — (a) and both (b) fail, (c) passes.
- **`### Verification ###` after R2 + R3 + R4 (`PYTHONPATH="$PWD\labs\vinlab;$PWD\apps\wired;$PWD\apps\ui"`, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`, no `-I`):**
  - Step 1 (`tests/unit/test_t_aud_858_unknown_year_basic_mode.py`): `4 passed in 0.33s` (exit 0).
  - Step 2 (`D1.py`): `vinlab.decoder.YearOutOfScopeError: Model year unknown; supported scope is 1990-2010` (exit 1; no `REPRO` line; matches C2).
  - Step 3 (`labs/vinlab` pytest): `452 passed, 8 skipped in 8.33s` (exit 0; +4 from new R4 test file; 0 deleted).
  - Step 4 (`apps/wired` pytest): `327 passed in 66.60s (0:01:06)` (exit 0).
  - Step 5 (`apps/ui` pytest): `171 passed in 23.94s` (exit 0).
  - Step 6 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 120/274 passed (43.80%)` (exit 0; BASE was `Accuracy Cases: 122/274 passed (44.53%)`; reported per R5, never tuned).
  - Step 7 (`git status --porcelain`): shows only files authorized by `### Files to touch ###` plus pre-existing plan-phase files (`corrections/T-AUD-858_plan_correction_1.md`, `progress_notes/T-AUD-858.blocker.json`); `case_library.html` untouched.

## CODE REVIEW

1. **Scope (BLOCKING) — PASS:** Every edited line traces to R2 (`decoder.py`, `10_decode_scope_rules.md:222`), R3 (8 files in `labs/vinlab/tests/unit/`, including C1 in `test_wmi_brands.py`), or R4 (`test_t_aud_858_unknown_year_basic_mode.py`, `D3.py`). Out-of-scope items preserved: `overlay/switches.py` untouched, `downstream_o2_present` lines in `decoder.py` untouched, v7 corpus CSV untouched, `D1.py` untouched per C2.
2. **Contracts (BLOCKING) — PASS:** No new schema fields, keys, enum values, or public functions added (anti-orphan N/A). Existing `YearOutOfScopeError` is already consumed by `apps/ui/app.py` (`except YearOutOfScopeError`) and `apps/wired/wired/composition.py` (`except VINDecodeError`).
3. **Provenance (BLOCKING) — PASS:** No new magic numeric literals introduced (`_YEAR_MIN`/`_YEAR_MAX` reused; `# wiki: labs/vinlab/wiki/10_decode_scope_rules.md §10.8` citation updated on the horizon line; wiki line 222 cites `T-AUD-858`).
4. **Boundaries (BLOCKING) — PASS:** No cross-lab imports added; `VinDNA` Pydantic model unchanged.
5. **Tests — PASS:** Offline unit tests only; no network; red gate confirmed before R2 edit; in-memory R2-revert mutant killed by (a) and both (b); BASE `DECODED`/`RESOLVED_FLOOR` preserved in `test_wmi_brands.py` per C1.
6. **Structural craft (WARNING) — PASS:** Minimal, clean diff (`10 files changed, 78 insertions(+), 49 deletions(-)` plus 2 new files); unused `Horizon` import and unreachable `model_year_unknown` dead branch removed cleanly; `ruff` and `pyright` report 0 errors.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-18T23:34:03Z | 2026-12-18T23:42:04Z | 8.0 | ABSENT |
| implement | 2026-12-18T23:59:17Z | 2026-12-19T00:04:39Z | 5.4 | ABSENT |
