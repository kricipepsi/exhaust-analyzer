# T-AUD-128 — OBDLab curb and high idle per vehicle with default bands

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-128` (expected per `.go.txt` lane rule instead of `fix/T-AUD-128`), `git status --porcelain` clean, all 11 precondition files exist (`checked`), step 1 before prints `557 passed, 2 skipped`, and step 2 before prints wired `193 passed` and ui `80 passed` (both match P1 and P2 before). Note: `grep -c "stress_idle_rpm_target" labs/obdlab/obdlab/core/state_bucketing.py` prints `3` (2 docstring lines + 1 tuple literal) rather than `1`.
(b) test fails for intended reason: before R1–R4, the new R5 tests fail because `ObdLabDnaView` lacks `idle_rpm_low` and `idle_rpm_high`, `_build_obd_dna_view` does not pass them, `obd_translation_rules.yaml` uses static `[650, 900]` and `[2200, 2800]` without `AT_LEAST 2000` or `fallback`, and `_condition_matches` only resolves `stress_idle_rpm_target` without `fallback` or `AT_LEAST`.
(c) independently derived decisive expected value compared with test:
  - Test 1: `rpm=800`, `dna_view=None` -> `STABILIZED_IDLE` uses `fallback: [650, 900]` -> matches `STABILIZED_IDLE` directly (no `bucket_fallback` log).
  - Test 2: `rpm=1050`, `idle_rpm_low=1000` -> `1000 ± 10%` = `[900, 1100]` -> matches `STABILIZED_IDLE` directly (no `bucket_fallback` log).
  - Test 3: `rpm=2700`, `dna_view=None` -> `fallback: [2500, 3000]` and `2700 >= 2000` -> `REGULATORY_HIGH_IDLE`.
  - Test 4: `rpm=2400`, `dna_view=None` -> `2400` outside `[2500, 3000]` -> not `REGULATORY_HIGH_IDLE`.
  - Test 5: `rpm=2300`, `idle_rpm_high=2427` -> `2427 ± 10%` = `[2184.3, 2669.7]` and `2300 >= 2000` -> `REGULATORY_HIGH_IDLE`.
  - Test 6: `rpm=1950`, `idle_rpm_high=2100` -> `2100 ± 10%` = `[1890, 2310]` matches, but `1950 < 2000` fails `AT_LEAST 2000` -> not `REGULATORY_HIGH_IDLE`.
  - Test 7: `rpm=3700`, `stress_idle_rpm_target=3750` -> `3750 ± 10%` = `[3375, 4125]` -> `STRESS_IDLE`.
(d) no contradiction or missing decision prevents implementation: R1–R6, P1–P4, and `IDLE_RPM_SOLUTION.md` decisions 1–2 fully specify the schema fields, composition mapping, bucketer operator/fallback, YAML rules, comments, and tests.
(e) teach-back: Add `idle_rpm_low` and `idle_rpm_high` to `ObdLabDnaView` and wire them in `_build_obd_dna_view`, update `state_bucketing.py`, `obd_translation_rules.yaml`, and `vocabulary.py` so `STABILIZED_IDLE` and `REGULATORY_HIGH_IDLE` bucket around per-vehicle DNA idle speeds (±10%, falling back to `[650, 900]` and `[2500, 3000]`, with a `2000` RPM floor for high idle), and update the tests and logset case 18. Decisive checks are Verification steps 1–4 matching P1 (`564 passed, 2 skipped`), P2 (wired `194 passed`, ui `80 passed`), ruff `All checks passed!`, and P3 (`changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`), plus M1–M4 each failing its targeted test.

## Assumptions worked past
- Lane rule (`.go.txt`): working branch is `agy/T-AUD-128` instead of `fix/T-AUD-128`; no `git commit`, `git push`, `git switch`, or `git checkout` will be run.
- `grep -c "stress_idle_rpm_target" labs/obdlab/obdlab/core/state_bucketing.py` returns `3` (2 docstring lines + 1 tuple literal in `_condition_matches` at line 106) rather than `1`; R3 targets the one-name tuple in `_condition_matches` (called by `_rule_matches`).
- R3 states "In `_rule_matches`:" while the one-name tuple and operator dispatch live in its helper `_condition_matches` in `state_bucketing.py`; `_DNA_FIELDS` is added at module level and used in `_condition_matches`.

## Plan / Signatures & Boundary Cases
- `ObdLabDnaView` (`labs/obdlab/obdlab/schemas/dna_view.py`): add `idle_rpm_low: int | None = Field(default=None)` and `idle_rpm_high: int | None = Field(default=None)` above `stress_idle_rpm_target`.
- `_build_obd_dna_view(vin_dna: dict[str, Any]) -> ObdLabDnaView` (`apps/wired/wired/composition.py`): pass `idle_rpm_low=vin_dna.get("idle_rpm_low")` and `idle_rpm_high=vin_dna.get("idle_rpm_high")`.
- `_DNA_FIELDS = ("stress_idle_rpm_target", "idle_rpm_low", "idle_rpm_high")` and `_condition_matches(cond: dict[str, Any], pids: dict[str, Any], dna_view: ObdLabDnaView | None) -> bool` (`labs/obdlab/obdlab/core/state_bucketing.py`):
  - Boundary cases: `dna_view is None` or `getattr(dna_view, raw_value, None) is None` -> if `"fallback"` in `cond`, evaluate as `BETWEEN` `cond["fallback"]`, else return `False` (`stress_idle_rpm_target` has no fallback); `actual is None` -> `False` for `AT_LEAST` (and `BETWEEN`/`APPROXIMATELY`); `engine_rpm < 2000` with `idle_rpm_high=2100` -> fails `AT_LEAST 2000`.
  - Approach chosen: in `_condition_matches`, rewrite local `operator = "BETWEEN"` and `value = cond["fallback"]` when DNA field resolves to `None` and `"fallback"` is present, reusing the existing `BETWEEN` branch cleanly; rejected duplicating range-check logic inside the DNA-resolution block.

## Mutants
- **M1** (drop `fallback` branch in `state_bucketing.py`): `2 failed, 5 passed` in `tests/unit/test_state_bucketing.py` — test 3 (`test_high_idle_default_band_when_view_none`) failed (`STABILIZED_IDLE != REGULATORY_HIGH_IDLE`) and test 1 (`test_curb_idle_default_band_when_view_none`) failed (`bucket_fallback` logged); reverted.
- **M2** (resolve only `stress_idle_rpm_target` in `_DNA_FIELDS`): `7 failed` in `tests/unit/test_state_bucketing.py` — including test 5 (`test_high_idle_per_vehicle_dna_value`), failing with `TypeError: can't multiply sequence by non-int of type 'float'` when `"idle_rpm_low"`/`"idle_rpm_high"` reach `APPROXIMATELY` unresolved; reverted.
- **M3** (delete `AT_LEAST` condition from `REGULATORY_HIGH_IDLE` in `obd_translation_rules.yaml`): `1 failed, 6 passed` in `tests/unit/test_state_bucketing.py` — test 6 (`test_high_idle_floor_blocks_below_2000_even_within_dna_band`) failed (`REGULATORY_HIGH_IDLE != REGULATORY_HIGH_IDLE`); reverted.
- **M4** (drop `idle_rpm_high` from `_build_obd_dna_view` in `apps/wired/wired/composition.py`): `1 failed, 7 passed` in `apps/wired/tests/test_composition.py` — `test_obd_dna_view_carries_idle_speeds` failed (`assert None == 2500`); reverted.

## VERIFICATION GATE
- Step 1 (`labs/obdlab` pytest): PASS — `564 passed, 2 skipped in 1.91s` (before: `557 passed, 2 skipped in 1.81s`; +7 new tests in `tests/unit/test_state_bucketing.py`).
- Step 2 (`apps/wired/tests` + `apps/ui` pytest): PASS — wired `194 passed in 10.63s` (before: `193 passed in 10.90s`; +1 new test `test_obd_dna_view_carries_idle_speeds`), ui `80 passed in 8.08s` (before: `80 passed in 8.20s`).
- Step 3 (`ruff check --no-cache` on all 7 touched `.py` files): PASS — `All checks passed!`.
- Step 4 (`verdicts.py` -> `C:/4DApp/recheck/T-AUD-128/after.json`, then `corpus_delta.py`): PASS — `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.
- `git status --porcelain`: clean scope-only (`8` modified files + `test_state_bucketing.py` + `T-AUD-128.md`, plus `RESULT_T-AUD-128.md` and `C:/4DApp/recheck/T-AUD-128/after.json`).

## CODE REVIEW
- **Scope:** All edits match R1–R6 and `### Files to touch ###`; out-of-scope items (no-match `STABILIZED_IDLE` fallback, wikis/docs, GASLab/COMLab, load bounds, `COLD_OPEN_LOOP_INVALID`, rule order) untouched.
- **Contracts & Anti-orphan:** `ObdLabDnaView.idle_rpm_low` and `idle_rpm_high` are populated in `apps/wired/wired/composition.py` (`_build_obd_dna_view`) and read in `labs/obdlab/obdlab/core/state_bucketing.py` (`_DNA_FIELDS`) via `labs/obdlab/obdlab/config/obd_translation_rules.yaml`.
- **Provenance & Craft:** Comments in `dna_view.py`, `vocabulary.py`, `state_bucketing.py`, and `obd_translation_rules.yaml` cite the wiki / `IDLE_RPM_SOLUTION.md` decisions 1–2 and P4 bands (`[650, 900]`, `[2500, 3000]`, `2000` floor, `10`% tolerance). No duplicated logic; `fallback` reuses the `BETWEEN` operator branch.
- **Static checks:** `ruff check --select S` on the 4 touched production `.py` files printed `All checks passed!`; `pyright` reported 0 errors on all 5 OBDLab `.py` files, `test_composition.py`, and `_build_obd_dna_view` (6 pre-existing `reportArgumentType` errors at lines 265 and 633–643 of `composition.py` untouched).

## Time
phase | start (UTC) | end (UTC) | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-07T15:06:58Z | 2026-12-07T15:11:24Z | 4.43 | ABSENT
