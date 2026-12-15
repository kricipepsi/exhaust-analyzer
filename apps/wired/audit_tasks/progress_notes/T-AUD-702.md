# T-AUD-702 Progress Note — `vinlab` euro unknown

## Baseline (First action & Preconditions)
- Branch: `agy/T-AUD-702` (expected per lane rule)
- `BASE`: `e03bc7b6`
- `git status --porcelain`: empty
- P0: `labs/vinlab/vinlab/models.py:210`: `euro_emission_category: EuroEmissionCategory = EuroEmissionCategory.EURO_1`
- Non-test `euro_emission_category` lines (`labs`, `apps`, excluding `/tests/`): 31
- Preconditions: `checked` (all 4 files present)
- Baseline Verification step 1 (`F-C6-1.py`, Git Bash, `PYTHONPATH=C:/4DApp/.agy/T-AUD-702/labs/vinlab;C:/4DApp/.agy/T-AUD-702/apps/wired`):
  ```
  test_f1_horizon_follows_year_when_euro_unknown: PASS
  test_f1_year_fallback_has_no_production_caller: PASS
  decodes dated 2001-2010: 431; euro_emission_category EURO_1: 418
  ```
- Baseline Verification steps 2–4:
  - Step 2 (`labs/vinlab`): `441 passed, 8 skipped in 7.66s`
  - Step 3 (`apps/wired`): `212 passed in 8.07s`
  - Step 4 (`apps/ui`): `138 passed in 13.85s`

## Non-test readers of `euro_emission_category` (R2 / R3 precheck)
31 lines across 10 files (tests excluded):
1. `labs/vinlab/vinlab/models.py` (lines 39, 128, 210, 291, 295) — R1 target; `from_json` also needs `None` handling.
2. `labs/vinlab/vinlab/decoder.py` (lines 332, 363, 669, 723, 743) — R1 target (`_apply_vref_techmask` parameter/return type and fallback argument `None`).
3. `labs/vinlab/vinlab/overlay/horizon.py` (lines 1, 25, 31) — docstring/error message only; no change needed.
4. `apps/wired/wired/composition.py` (lines 188, 553, 733, 738, 772) — R2 target (`str(vin_dna.get("euro_emission_category", "EURO_6"))` and `str(vin_dna.get("euro_emission_category"))` must not turn `None` into `"None"`).
5. `apps/wired/fl_tasks/capture_upstream_evidence.py` (line 122) — `str(vin_dna.get("euro_emission_category", "EURO_6"))` would turn `None` into `"None"`; needs `or "EURO_6"`.
6. `labs/comlab/comlab/schemas/ingestion.py` (line 100) — `VinDNA.euro_emission_category: EuroEmissionCategory` (not populated by `apps/wired` `OrchestratorRequest`; may optionally be made `EuroEmissionCategory | None = None` if COMLab `VinDNA` ingests raw `vin_dna`).
7. `labs/comlab/comlab/core/horizon_context_injector.py` (lines 47, 100) — docstrings only; no change needed.
8. `labs/dtclab/dtclab/core/mode06_evaluator.py` (lines 83, 93, 121, 138, 147) — already typed `EuroEmissionCategory | None = None`; no change needed.
9. `labs/dtclab/dtclab/schemas/dna_view.py` (line 94) — `DtcLabDnaView.euro_emission_category: EuroEmissionCategory` (DTCLab enum has `"UNKNOWN"`, mapped by `composition.py`); no change needed.
10. `labs/gaslab/gaslab/dna_view.py` (line 31) & `labs/gaslab/gaslab/resolution.py` (line 50) — `GasLabDnaView.euro_emission_category: str`, populated by `composition.py:553`; no change needed.

Total non-test readers needing a change: at most 4–5 (<= 6), so R3 is **not** triggered.

## Readiness challenge (updated on redispatch 2026-12-13T22:29:21Z)
Cowork upheld both prior UNSATISFIABLE findings and updated `F-C6-1.py`, `F-C6-4.py`, `audit/scratch/C6/c6_lib.py`, and `audit/scratch/C6/test_c6_probes.py` to be `None`-safe. Removed `T-AUD-702.blocker.json` and resumed.

- (a) Starting state matches task: YES (`BASE` `e03bc7b6`, branch `agy/T-AUD-702`, P0 at `labs/vinlab/vinlab/models.py:210`, P1 `418` of `431`, all 3 pytest suites match base counts; Cowork's 5 pre-existing modified files preserved untouched).
- (b) Test fails for intended reason: YES — `tests/unit/test_t_aud_702_euro_unknown.py` on base failed 4/5 (`1 passed` = known-euro pin):
  - `tests/unit/test_t_aud_702_euro_unknown.py:19: AssertionError: assert <EuroEmissionCategory.EURO_1: 'EURO_1'> is None`
  - `tests/unit/test_t_aud_702_euro_unknown.py:26: AssertionError: assert <EuroEmissionCategory.EURO_1: 'EURO_1'> is None`
  - `tests/unit/test_t_aud_702_euro_unknown.py:41: AssertionError: assert 'EURO_1' is None`
  - `tests/unit/test_t_aud_702_euro_unknown.py:59: AssertionError: assert 'None' != 'None'`
- (c) Independently derived decisive expected value compared with test: YES — `WVWZZZ1KZAP012480` is a 2010 VW Golf (`BSE`, no `euro_norm` in `vref.db`), so R1 requires `euro_emission_category is None` and year-derived `Horizon.ADAPTIVE`; `VF7SA5FR8AW511081` (`5FR`, `euro5` in `vref.db`) stays `EuroEmissionCategory.EURO_5` / `Horizon.MODERN`; `composition` must treat `None` identically to absent without stringifying `None` to `"None"`.
- (d) No contradiction or missing decision prevents implementation: YES (both prior UNSATISFIABLE probe defects are resolved in the worktree).
- (e) Teach-back: `VinDNA.euro_emission_category` becomes `EuroEmissionCategory | None = None`, fallback decodes and unrecognised/missing `vref.db` `euro_norm` values produce `None` while keeping year-derived `resolved_horizon`, and all non-test consumers treat `None` identically to absent. Decisive check: `F-C6-1.py` reports both test lines `PASS` and 2001–2010 `EURO_1` count far below 418, and all three pytest suites (`labs/vinlab`, `apps/wired`, `apps/ui`) pass with the new unit tests.

Assumptions worked past:
- `labs/comlab/comlab/schemas/ingestion.py:100` (`VinDNA.euro_emission_category`) is a dead/unpopulated COMLab mirror not instantiated by `apps/wired/wired/composition.py` (`OrchestratorRequest`); left untouched to stay minimal and avoid altering COMLab schema outside R1/R2.
- `apps/wired/wired/composition.py:772` (`_build_fallback_vin_dna`) is the undecodable-VIN MODERN/NONE fallback dict, not a reader; left unchanged.
- In `apps/wired/wired/composition.py:553` (`_build_gas_dna_view`), both absent and `None` map to `"UNKNOWN"` (GASLab `_euro_thresholds` maps any non-1..5 string, including `"EURO_6"` and `"UNKNOWN"`, to `_EURO_THRESHOLDS["4"]`).

## Design & boundary cases (before first production edit)
- Signatures:
  - `labs/vinlab/vinlab/models.py`: `VinDNA.euro_emission_category: EuroEmissionCategory | None = None`; `_derive_horizon_from_euro(euro: EuroEmissionCategory | None) -> Horizon`; `VinDNA.from_json(cls, payload: dict[str, Any]) -> VinDNA` (accepts `None` or missing `euro_emission_category`; invalid non-None strings still raise `ValueError`).
  - `labs/vinlab/vinlab/decoder.py`: `_normalise_euro(raw: str | None) -> str | None` (returns `None` when `raw` is `None` or unrecognised); `_apply_vref_techmask(..., euro_emission_category: EuroEmissionCategory | None, ...) -> tuple[..., EuroEmissionCategory | None, ...]`; fallback passes `None` instead of `EuroEmissionCategory.EURO_1`; horizon checks `if _euro_emission_category is not None:`.
  - `apps/wired/wired/composition.py`: `_derive_horizon(euro: str | None) -> str`; `_diagnose` passes `vin_dna.get("euro_emission_category")` without `str(...)`; `_build_gas_dna_view` uses `str(vin_dna.get("euro_emission_category") or "UNKNOWN")`; `_build_dtc_dna_view` checks `raw_euro = vin_dna.get("euro_emission_category"); euro = str(raw_euro) if raw_euro is not None else None`.
  - `apps/wired/fl_tasks/capture_upstream_evidence.py`: `_build_vin_dna` passes `vin_dna.get("euro_emission_category")` to `_derive_horizon(...)`.
- Boundary cases: `euro_norm` is `None`, `""`, `"  "`, unrecognised string (`"Euro IV"`), recognised mixed-case (`" EuRo 4 "`), no `vref.db` row, out-of-window `vref.db` row, `VinDNA.from_json` with `None` / absent / `"EURO_99"`, `composition` with `euro_emission_category: None` vs absent key.
- Approach chosen vs rejected: Return `None` directly from `_normalise_euro` and pass `None` into `_apply_vref_techmask` so both no-row and null/unrecognised-`euro_norm` paths converge to `None` cleanly. Rejected keeping `_normalise_euro` returning `"EURO_1"` and overriding later, which would hide a stale default.

## Prior Blocked Record (Resolved by Cowork)
Both hard findings below were upheld by Cowork and fixed in the worktree (`F-C6-1.py`, `F-C6-4.py`, `c6_lib.py`, `test_c6_probes.py`); `T-AUD-702.blocker.json` was removed on resume.

1. **UNSATISFIABLE (hard) — `audit/recheck_20261213/probes_C5_C6/F-C6-1.py:33`**
   - Task anchor: `apps/wired/audit_tasks/T-AUD-702_vinlab_euro_unknown_702(2).md:117`
   - Task says: `- Step 1: EURO_1 count far below 418 (only decodes that state EURO_1); both test lines PASS.` (with R1 at line 46 requiring `EuroEmissionCategory | None = None` on fallback decodes, and Out of scope at line 99 forbidding edits to `audit/recheck_20261213/`).
   - Tree says: `audit/recheck_20261213/probes_C5_C6/F-C6-1.py:33`: `euro1 += d.euro_emission_category.value == "EURO_1"`.
   - Effect: For the ~418 fallback decodes dated 2001–2010 whose `euro_emission_category` becomes `None` under R1, `d.euro_emission_category.value` raises `AttributeError: 'NoneType' object has no attribute 'value'`, crashing `F-C6-1.py` before printing the after-state line.
   - Settling command:
     ```bash
     grep -n 'EURO_1 count far below 418\|euro_emission_category\.value' 'apps/wired/audit_tasks/T-AUD-702_vinlab_euro_unknown_702(2).md' audit/recheck_20261213/probes_C5_C6/F-C6-1.py
     ```

2. **UNSATISFIABLE (hard) — `audit/scratch/C6/c6_lib.py:64`**
   - Task anchor: `apps/wired/audit_tasks/T-AUD-702_vinlab_euro_unknown_702(2).md:117`
   - Task says: `- Step 1: EURO_1 count far below 418 (only decodes that state EURO_1); both test lines PASS.`
   - Tree says: `audit/scratch/C6/c6_lib.py:64`: `f"euro={d.euro_emission_category.value} horizon={d.resolved_horizon.value} "`.
   - Effect: `F-C6-1.py:23` runs `test_f1_horizon_follows_year_when_euro_unknown`, which calls `L.summary("WVWZZZ1KZAP012480")` at `audit/scratch/C6/test_c6_probes.py:68-69`. On the base, `WVWZZZ1KZAP012480` is a 2010 fallback decode (`engine='BSE'`, no `euro_norm` in `vref.db`, `euro=EURO_1`, `horizon=HORIZON_ADAPTIVE`). Under R1 its `euro_emission_category` is `None`, so `c6_lib.py:64` raises `AttributeError`, causing `test_f1_horizon_follows_year_when_euro_unknown` to print `FAIL AttributeError` instead of `PASS`. Editing `audit/scratch/C6/c6_lib.py` is outside `### Files to touch ###` and forbidden by `writing-4dapp-python-code/SKILL.md`.
   - Settling command:
     ```bash
     grep -n 'EURO_1 count far below 418\|euro_emission_category\.value' 'apps/wired/audit_tasks/T-AUD-702_vinlab_euro_unknown_702(2).md' audit/scratch/C6/c6_lib.py && grep -n 'WVWZZZ1KZAP012480' audit/scratch/C6/test_c6_probes.py
     ```

## VERIFICATION GATE
- **Verdict:** `CLEAN`
- **Step 1 (`F-C6-1.py`, Git Bash, `PYTHONPATH=C:/4DApp/.agy/T-AUD-702/labs/vinlab;C:/4DApp/.agy/T-AUD-702/apps/wired`, `-X utf8 -B`):**
  ```
  test_f1_horizon_follows_year_when_euro_unknown: PASS
  test_f1_year_fallback_has_no_production_caller: PASS
  decodes dated 2001-2010: 431; euro_emission_category EURO_1: 0
  ```
  (Baseline was `418` of `431`; now `0` of `431`, both test lines `PASS`.)
- **Step 2 (`labs/vinlab` pytest):** `446 passed, 8 skipped in 8.19s` (baseline `441 passed, 8 skipped` + 5 NEW tests in `tests/unit/test_t_aud_702_euro_unknown.py`).
- **Step 3 (`apps/wired` pytest):** `212 passed in 8.14s` (baseline `212 passed`).
- **Step 4 (`apps/ui` pytest):** `138 passed in 11.30s` (baseline `138 passed`).
- **Step 5 (`git status --porcelain` & `git diff HEAD --stat`):** Only this row's authorised files plus Cowork's 5 pre-existing modified files (`apps/wired/audit_tasks/authoring/T-AUD-702.author.md`, `audit/recheck_20261213/probes_C5_C6/F-C6-1.py`, `audit/recheck_20261213/probes_C5_C6/F-C6-4.py`, `audit/scratch/C6/c6_lib.py`, `audit/scratch/C6/test_c6_probes.py`). `T-AUD-702.blocker.json` removed.
- **Static checks:**
  - `py_compile`: 0 errors on all 9 touched `.py` files.
  - `ruff check`: `All checks passed!` on all 9 touched `.py` files.
  - `ruff check --select S`: `All checks passed!` on all 4 touched production `.py` files.
  - `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: 0 errors in `labs/vinlab/vinlab/models.py`, `labs/vinlab/vinlab/decoder.py`, `labs/vinlab/tests/unit/test_t_aud_702_euro_unknown.py`; 0 errors on touched lines in `apps/wired/wired/composition.py` and `apps/wired/fl_tasks/capture_upstream_evidence.py` (7 pre-existing errors on untouched lines 149, 272, 660–670).
  - `audit/tools/isolation.py`: `violations: 4` (unchanged; 4 pre-existing R0-2 lines in `labs/comlab/tests/unit/`).

## CODE REVIEW
1. **Scope (BLOCKING):** PASS — Every edit traces directly to R1, R2, or R4. Out-of-scope items (F-C6-7 check digit, F-C6-6 O2 type, probes, claim registers) untouched.
2. **Contracts (BLOCKING):** PASS — No new COMLab payload field added; existing `euro_emission_category` contract narrowed to `EuroEmissionCategory | None = None` with `None` handled at every non-test consumer boundary (`composition.py`, `capture_upstream_evidence.py`, `models.py`, `decoder.py`).
3. **Provenance (BLOCKING):** PASS — No new numeric literals introduced.
4. **Boundaries (BLOCKING):** PASS — `audit/tools/isolation.py` stays at `violations: 4`; no cross-lab static Python imports added in `labs/vinlab`.
5. **Tests:** PASS — 5 new unit tests in `labs/vinlab/tests/unit/test_t_aud_702_euro_unknown.py` (4 failed on base for the finding's reason, 1 known-euro pin; all 5 pass after). Existing vinlab tests and pre-refactor fixtures pinning the old `EURO_1` default updated in place for that assertion only.
6. **Structural craft (WARNING):** Clean; `_normalise_euro` returns `None` on unknown so both no-row and null/unrecognised `euro_norm` paths converge to `None` without redundant checks.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck | 2026-12-13T22:10:13Z | 2026-12-13T22:12:22Z | 2.15 | ABSENT |
| implement + verify (redispatch) | 2026-12-13T22:29:21Z | 2026-12-13T22:33:36Z | 4.25 | ABSENT |
