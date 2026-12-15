# Progress Note — T-AUD-740 (GASLab mutation tests: F-P4-3, F-P4-4)

## Baseline (First action & Preconditions)

- Start UTC: `2026-12-13T22:20:54Z`
- `git status --porcelain`: empty
- `git branch --show-current`: `agy/T-AUD-740` (expected per lane rules; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `git rev-parse --short HEAD` (`BASE`): `e03bc7b6`
- Preconditions: `labs/gaslab/gaslab/resolution.py`, `labs/gaslab/gaslab/rule_engine.py`, `audit/recheck_20261213/probes_P1-P5/F-P4-3.py`, `audit/recheck_20261213/probes_P1-P5/F-P4-4.py` — all present (`checked`).

Baseline Verification steps 1–2:
```text
ORIGINAL copy: 314 passed, 1 skipped, 4 deselected in 12.47s | MUTANT F-P4-3: 314 passed, 1 skipped, 4 deselected in 12.71s | failing only under the mutant: 0 {} []
ORIGINAL copy: 314 passed, 1 skipped, 4 deselected in 12.97s | MUTANT F-P4-4: 314 passed, 1 skipped, 4 deselected in 12.08s | failing only under the mutant: 0 {} []
```

## Readiness challenge

- (a) Starting state matches task: clean working tree at `e03bc7b6` on `agy/T-AUD-740`, all 4 precondition files exist, and both baseline probes report `314 passed, 1 skipped, 4 deselected` with `failing only under the mutant: 0 {} []`.
- (b) Test fails for intended reason: on the baseline both mutants survive (0 catchers). Under the F-P4-3 mutant (`and` -> `or` on `has_weak_delta`), a test with exactly one operand true (`idle_is_weak=True, high_is_working=False` or `idle_is_weak=False, high_is_working=True`) fails because `CATALYST_NOT_LIGHTING_OFF` survives instead of being pruned (`[]`). Under the F-P4-4 mutant (deleting the `volumetric_sum <= 16.0` arm in `rule_engine.py`), a collision reading with `14.0 <= sum <= 16.0` and `hc <= 100` falls through to `if reading.hc <= 100:` and returns `(EXHAUST_AIR_LEAK, VALID)` instead of `(RICH_MISFIRE, VALID)`.
- (c) Independently derived decisive expected value compared with test:
  - F-P4-3 (`labs/gaslab/gaslab/resolution.py:540`): `has_weak_delta = idle_is_weak and high_is_working` requires healthy lambda `[0.98, 1.02]` at both speeds (`GAS_WIKI §7.6`). With `weak_idle` (`hc=100, co=0.7, co2=14.0, o2=0.5, nox=50`, `lambda_chem=0.9990`, `idle_is_weak=True`, `high_is_working=False`) paired with `reading_high=weak_idle`, `has_weak_delta=False` and `has_dead_both=False`, so `apply_differentiators(["CATALYST_NOT_LIGHTING_OFF"], ...)` returns `[]` (under `or`, it returns `["CATALYST_NOT_LIGHTING_OFF"]`). Symmetrically, `healthy_idle` (`hc=20, co=0.1, co2=14.8, o2=0.2, nox=30`, `lambda_chem=1.0058`, `idle_is_weak=False`) paired with `working_high` (`hc=20, co=0.1, co2=15.0, o2=0.2, nox=30`, `lambda_chem=1.0057`, `high_is_working=True`) also returns `[]` (under `or`, `["CATALYST_NOT_LIGHTING_OFF"]`).
  - F-P4-4 (`labs/gaslab/gaslab/rule_engine.py:408-409`): `reading = GasReading(hc=80, co=1.0, co2=11.5, o2=2.5, nox=80)` has `volumetric_sum = 15.0` (in `[14, 16]` -> `SampleValidity.VALID`, `GASWIKI-04 §4.1`), `co=1.0 > 0.3` (cat), `o2=2.5 > 2.0`, and `hc=80 <= 100`. The `volumetric_sum <= 16.0` arm returns `(ChemicalSignature.RICH_MISFIRE, SampleValidity.VALID)`; deleting the arm falls through to `reading.hc <= 100` and returns `(ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.VALID)`.
- (d) No contradiction or missing decision prevents implementation: tests-only (R3), single new file `labs/gaslab/tests/unit/test_t_aud_740_mutants.py`, no production edits.
- (e) Teach-back: Add unit tests in `labs/gaslab/tests/unit/test_t_aud_740_mutants.py` that exercise the two asymmetric operand states of `has_weak_delta` in `resolution.py` and the `hc <= 100` collision-rule sample inside the 14–16 % triangle band in `rule_engine.py`. The decisive check is that both `F-P4-3.py` and `F-P4-4.py` report `failing only under the mutant: >= 1` naming the new tests, while the full `labs/gaslab` pytest suite passes with no failures or errors.

## Assumptions worked past

- R4 notes "Every NEW test must fail on the base for the finding's reason": because R3 forbids editing `labs/gaslab/gaslab/` and this row kills surviving mutants on already-correct production code, the new tests pass on the unmutated base and fail under the F-P4-3 and F-P4-4 mutants. Both baseline probe survival (`0`) and mutant-catching failure assertions are recorded.
- Lane rules override git commit/branch instructions: no `git commit` is run; branch `agy/T-AUD-740` is expected.

## Mutant-catching assertions (R4)

- F-P4-3 (`labs/gaslab/tests/unit/test_t_aud_740_mutants.py:62`): `assert survivors == []` — fails with `AssertionError` on both `idle_weak_only` and `high_working_only` under the `and -> or` mutant (`survivors == ['CATALYST_NOT_LIGHTING_OFF']`).
- F-P4-4 (`labs/gaslab/tests/unit/test_t_aud_740_mutants.py:89`): `assert classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology) == (ChemicalSignature.RICH_MISFIRE, SampleValidity.VALID)` — fails with `AssertionError` on both `sum_15_0_low_hc` and `sum_16_0_edge_hc_100` under the arm-deleted mutant (falls through to `(ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.VALID)`).

## VERIFICATION GATE

- Verdict: `CLEAN`
- Static checks on `labs/gaslab/tests/unit/test_t_aud_740_mutants.py`:
  - `C:/4DApp/.venv/Scripts/python.exe -m py_compile labs/gaslab/tests/unit/test_t_aud_740_mutants.py` -> exit 0
  - `py -m ruff check labs/gaslab/tests/unit/test_t_aud_740_mutants.py` -> `All checks passed!` (exit 0)
  - `py -m ruff check --select S --ignore S101 labs/gaslab/tests/unit/test_t_aud_740_mutants.py` -> `All checks passed!` (exit 0)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/gaslab/tests/unit/test_t_aud_740_mutants.py` -> `0 errors, 0 warnings, 0 informations` (exit 0)
- Step 1 (`F-P4-3.py`):
  `ORIGINAL copy: 319 passed, 1 skipped, 4 deselected in 12.51s | MUTANT F-P4-3: 2 failed, 317 passed, 1 skipped, 4 deselected in 12.67s | failing only under the mutant: 2 {'AssertionError': 2} ['tests/unit/test_t_aud_740_mutants.py::test_f_p4_3_has_weak_delta_requires_both_operands[high_working_only]', 'tests/unit/test_t_aud_740_mutants.py::test_f_p4_3_has_weak_delta_requires_both_operands[idle_weak_only]']`
- Step 2 (`F-P4-4.py`):
  `ORIGINAL copy: 319 passed, 1 skipped, 4 deselected in 13.64s | MUTANT F-P4-4: 2 failed, 317 passed, 1 skipped, 4 deselected in 12.44s | failing only under the mutant: 2 {'AssertionError': 2} ['tests/unit/test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[sum_15_0_low_hc]', 'tests/unit/test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[sum_16_0_edge_hc_100]']`
- Step 3 (`labs/gaslab` pytest):
  `319 passed, 1 skipped, 4 deselected in 12.14s` (314 base + 5 new tests; 0 failed, 0 errors).
- Step 4 (`git diff HEAD --stat` & `git status --porcelain`): only the 3 authorised files in `### Files to touch ###`.

## CODE REVIEW

- Axis 1 — Scope (BLOCKING): PASS. Only `labs/gaslab/tests/unit/test_t_aud_740_mutants.py` (plus progress note and RESULT) created; zero changes under `labs/gaslab/gaslab/` (R3) or probes.
- Axis 2 — Contracts (BLOCKING): PASS. Tests-only row; no payload/schema changes.
- Axis 3 — Provenance (BLOCKING): PASS. Numeric test inputs carry `# wiki: GAS_WIKI §7.6` and `# wiki: GAS_WIKI §8.5` citations matching `resolution.py` and `rule_engine.py`.
- Axis 4 — Boundaries (BLOCKING): PASS. Imports stay within `gaslab.*` and `pytest`.
- Axis 5 — Tests: PASS. Pure unit tests, no network, no live app, deterministic, 5/5 pass on base, 2 catchers per mutant.
- Axis 6 — Structural craft (WARNING): PASS. Clean parametrization and readable IDs matching `test_t_gasa_2_collision_validity.py`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation & verification | 2026-12-13T22:20:54Z | 2026-12-13T22:23:54Z | 3.0 | ABSENT |
