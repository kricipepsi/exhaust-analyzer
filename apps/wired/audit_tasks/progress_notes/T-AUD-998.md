# Progress Note — T-AUD-998

## Baseline (`BASE` = `06a30e4b`, branch `agy/T-AUD-998`)

- Clock start (UTC): `2026-12-19T18:31:16Z`
- `git status --porcelain`: clean (empty)
- `git branch --show-current`: `agy/T-AUD-998` (expected per worktree lane rule)
- `git rev-parse --short HEAD`: `06a30e4b`
- Preconditions: `checked` (all 4 files present)
- Worktree import check: `C:\4DApp\.agy\T-AUD-998\labs\comlab\registry\__init__.py`
- Verification step 1 (base): `829 passed, 5 skipped in 5.71s` (matches P1)
- Verification step 2 (base): `NOREPRO D8` (exit code 1; see soft `STATE-MISMATCH` finding — T-AUD-872 already resolved the `vl1 > vl3` conjunct of `D8.py`, while P2 (`VL-003` = `0.9` on `RICH_MIXTURE`, MAP 60, trims 25/20) and the `map_kpa gt 50.0` / `LEAN_MIXTURE DEFINITIVE` defect are still live on `BASE`)
- Verification step 3 (base): `git restore labs/comlab/registry/docs/case_library.html` (clean)
- Verification step 4 (base): `git status --porcelain` (empty)

## Readiness challenge

- (a) Starting state matches task: `BASE` is `06a30e4b` on `agy/T-AUD-998`, P1 matches `829 passed, 5 skipped`, P2 matches (`VL-003` scores `0.9` on `RICH_MIXTURE`, MAP 60, trims 25/20), and `vacuum_leak.json` has `VL-003` with `map_kpa gt 50.0 GATING` and `LEAN_MIXTURE DEFINITIVE`; only `D8.py` already prints `NOREPRO D8` because T-AUD-872 fixed `vl1 > vl3` (recorded as a soft `STATE-MISMATCH` finding).
- (b) Test fails for intended reason: on `BASE`, `VL-003` scores `0.9` on `RICH_MIXTURE, MAP 85, trims 25/20` (because `LEAN_MIXTURE` is `DEFINITIVE`, not `GATING`) and `0.9` on `LEAN_MIXTURE, MAP 60, trims 25/20` (because `map_kpa gt 50.0`, not `80.0`), so decisive NEW tests R2(a) and R2(b) fail on `BASE` while PIN R2(c) passes (`0.9 > 0.85`).
- (c) Independently derived decisive expected values from `integration_shim._score_rule_base`: after R1(a) (`map_kpa gt 80.0 GATING`) and R1(b) (`LEAN_MIXTURE GATING`), (a) `RICH_MIXTURE, MAP 85` fails `LEAN_MIXTURE` gate -> `VL-003 = None`; (b) `LEAN_MIXTURE, MAP 60` fails `map_kpa gt 80.0` gate -> `VL-003 = None`, while `VL-001` passes `LEAN_MIXTURE` gate + 3 `SUGGESTIVE` rows -> `min(0.80 + 0.15, 0.85) = 0.85`; (c) `LEAN_MIXTURE, MAP 85` passes both `VL-003` gates + 2 `SUGGESTIVE` rows -> `min(0.85 + 0.10, 0.90) = 0.90 > 0.85 = VL-001`. Matches R2 exactly.
- (d) No contradiction or missing decision prevents implementation: R1, R2, R3, and `### Files to touch ###` are explicit and consistent; the three soft findings (`D8.py` baseline `NOREPRO`, plus the two R3 re-pins) are recorded in `T-AUD-998.blocker.json` with `stopped: false`.
- (e) Teach-back: Update `VL-003` in `labs/comlab/registry/rules/vacuum_leak.json` so `map_kpa` gates above `80.0` kPa and `LEAN_MIXTURE` chemistry is `GATING`, then add the three R2 tests and re-pin the two R3 tests. Decisive checks: R2(a) (`RICH_MIXTURE`, MAP 85 -> `VL-003 is None`) and R2(b) (`LEAN_MIXTURE`, MAP 60 -> `VL-003 is None` and `VL-001 is not None`) fail on `BASE` and pass after R1, with the full registry suite at `832 passed, 5 skipped` and `D8.py` printing `NOREPRO D8`.

## Assumptions worked past

- `audit/logic_20261213/probes/T-AUD-776/D8.py` already prints `NOREPRO D8` on `BASE` because T-AUD-872 already fixed the `vl1 > vl3` conjunct (`0.9 > 0.85`). Proceeded with R1/R2/R3 because the T-AUD-998 defect itself (P2: `VL-003 = 0.9` on `RICH_MIXTURE`, and `map_kpa gt 50.0` / `LEAN_MIXTURE DEFINITIVE`) is live on `BASE` and decisive tests R2(a)/(b) fail on `BASE`.
- In `labs/comlab/registry/tests/test_vacuum_leak_rules.py`, updated `test_vl003_lean_mixture_definitive` to assert `EvidenceTier.GATING` and updated its message to `VL-003: missing LEAN_MIXTURE GATING chemistry` (keeping the function name to minimize diff churn), and updated `test_vl003_map_gating` to `80.0` and `VL-003: missing map_kpa gt 80.0 GATING OBD`.
- Lane rules in `T-AUD-998.go.txt` override git commit/checkout steps: no `git commit` run (Cowork commits on promotion), and `git restore labs/comlab/registry/docs/case_library.html` used to restore `case_library.html`.

## Red gate on `BASE` (before R1)

Command: `pytest -p no:cacheprovider -v tests/test_t_aud_998_vl003_near_atmospheric.py` (with `PYTHONPATH=C:/4DApp/.agy/T-AUD-998/labs/comlab`, `PYTHONDONTWRITEBYTECODE=1`):
- `test_vl003_does_not_score_on_rich_mixture_high_map` — **FAILED**: `AssertionError: Expected VL-003 score None on RICH_MIXTURE, got 0.9`
- `test_vl003_does_not_score_on_lean_elevated_map_60_while_vl001_scores` — **FAILED**: `AssertionError: Expected VL-003 score None at MAP 60 kPa, got 0.9`
- `test_vl003_outscores_vl001_on_lean_near_atmospheric_map_85` — **PASSED**
- Summary: `2 failed, 1 passed in 0.67s`

## Pre-R3 suite check (after R1 + R2, before R3)

- `3 failed, 829 passed, 5 skipped in 4.48s`
- The 3 failures were exclusively the two R3 files:
  - `tests/test_t_aud_872_vl003_ceiling.py::test_vl003_leads_vl001_on_probe_lean_reading`
  - `tests/test_vacuum_leak_rules.py::test_vl003_lean_mixture_definitive`
  - `tests/test_vacuum_leak_rules.py::test_vl003_map_gating`

## Soft findings (`apps/wired/audit_tasks/progress_notes/T-AUD-998.blocker.json`)

Validated `OK` (`1 record(s), 0 failing`) with `stopped: false`:
1. `STATE-MISMATCH` (soft): `D8.py` prints `NOREPRO D8` at `BASE` (`06a30e4b`) because T-AUD-872 already resolved `vl1 > vl3`.
2. `SCOPE` (soft, per R3): re-pinned `test_vacuum_leak_rules.py` VL-003 assertions (`50.0` -> `80.0`, `DEFINITIVE` -> `GATING`).
3. `SCOPE` (soft, per R3): re-pinned `test_t_aud_872_vl003_ceiling.py` decisive reading (`map_kpa=60.0` -> `map_kpa=85.0`, keeping `assert vl3 > vl1`).

## VERIFICATION GATE

- Verdict: `CLEAN`
- Step 1 (`labs/comlab/registry` pytest): `832 passed, 5 skipped in 4.84s` (exact match: P1 829 + 3 NEW tests, 0 failed, 0 errors).
- Step 2 (`audit/logic_20261213/probes/T-AUD-776/D8.py`): `NOREPRO D8`.
- Step 3 (`git restore labs/comlab/registry/docs/case_library.html`): restored cleanly, no output.
- Step 4 (`git status --porcelain`): shows only files in `### Files to touch ###` plus `T-AUD-998.blocker.json` (authorized by header/lane rules).
- Static checks on touched `.py` files:
  - `py_compile`: exit 0
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m ruff check --select S`: only `S101` (`assert` in pytest tests; 0 non-S101 findings)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)
- Mutant check (in-memory on `VL-003`):
  - Reverting R1(a) (`map_kpa` 80.0 -> 50.0) makes R2(b) score `0.9` (fails `is None` assert).
  - Reverting R1(b) (`LEAN_MIXTURE` `GATING` -> `DEFINITIVE`) makes R2(a) score `0.9` (fails `is None` assert).

## CODE REVIEW

- **Scope (BLOCKING):** PASS — diff touches only `VL-003` (`map_kpa` value `50.0 -> 80.0`, `LEAN_MIXTURE` tier `DEFINITIVE -> GATING`) in `labs/comlab/registry/rules/vacuum_leak.json`, adds `test_t_aud_998_vl003_near_atmospheric.py`, and applies the exact R3 re-pins in `test_vacuum_leak_rules.py` and `test_t_aud_872_vl003_ceiling.py`. `VL-001`, `VL-002`, `passes_cases`, `base_weight`, `confidence_ceiling`, and `D8.py` are untouched.
- **Contracts (BLOCKING):** PASS — no new payload fields or schema changes; `RuleSet.model_validate` passes.
- **Provenance (BLOCKING):** PASS — `80.0` kPa is pinned by P3 (answer 30 / 998-Q01) and retains `wiki_ref: "OBD_VOCABULARY §3"`; `LEAN_MIXTURE` retains `wiki_ref: "GAS_VOCABULARY §3"`.
- **Boundaries (BLOCKING):** PASS — no cross-lab imports (`test_no_lab_imports` passes).
- **Tests:** PASS — unit tests only, no network, red-gate verified on `BASE`, mutants verified.
- **Structural craft (WARNING):** PASS — new test file matches `test_t_aud_872_vl003_ceiling.py` and `D8.py` style (`from __future__ import annotations`, `_obs`, `rules_by_id` fixture).

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T18:31:16Z | 2026-12-19T18:33:51Z | 2.6 | ABSENT |
