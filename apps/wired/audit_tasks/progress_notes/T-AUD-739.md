# Progress Note — T-AUD-739

## Readiness challenge

- (a) Starting state matches task: `git status --porcelain` is empty; branch is `agy/T-AUD-739` (expected per lane rule); `BASE` is `f4b8ee25`; preconditions `checked` (all 3 required files present); baseline probes F-P4-2 and F-P4-6 ran and matched the expected pre-fix state.
- (b) Test fails for intended reason: under the F-P4-2 mutant (`if (mapping := table.get(tag)) is not None or True`), passing unmapped tag `"INJECTOR_HISTORY"` raises `TypeError` in `_discriminator_families`; under the F-P4-6 mutant (`min(old_score + self._discriminator_weight, 5.0)`), lifting a `0.95` rule by `0.10` leaves `scored_rules[i]["score"] == 1.05` instead of `1.0` (failing the exact `== 1.0` assertion and triggering rechoice over a `1.0` winner).
- (c) Independently derived decisive expected value compared with test: `INJECTOR_HISTORY` is absent from `labs/comlab/comlab/config/tag_discriminator.yaml` (`mappings` has 14 keys), so `_discriminator_families(["INJECTOR_HISTORY"], table) == set()` and `scored_rules` equals the no-tag run; `discriminator_weight` is `0.10`, so `min(0.95 + 0.10, 1.0) == 1.0` (mutant: `min(0.95 + 0.10, 5.0) == 1.05`).
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: We create `labs/comlab/tests/unit/test_t_aud_739_router_guards.py` (tests only, no edits to `fault_atlas_router.py`) pinning that an unmapped routing tag is neutral on scored candidates and that the discriminator lift caps the lift-site score at `1.0`. The decisive checks are probes F-P4-2 and F-P4-6 naming `test_t_aud_739_router_guards.py` as failing only under each mutant, and the `labs/comlab` pytest suite (`registry tests`) passing cleanly.

## Assumptions worked past

- R4 states "Every NEW test must fail on the base for the finding's reason"; because R3 is tests-only on guards that already exist in `fault_atlas_router.py`, the new tests pass on the unmutated base and fail under the F-P4-2 and F-P4-6 mutants (consistent with Goal and Verification steps 1-2).

## Baseline (before edits)

- Start (UTC): `2026-12-13T22:54:40Z`
- Branch: `agy/T-AUD-739`
- `BASE`: `f4b8ee25`
- `git status --porcelain`: clean (empty)
- Preconditions: `checked`
- Probe F-P4-2 (base):
  ```
  ORIGINAL copy: 5 failed, 398 passed in 7.38s | MUTANT F-P4-2: 6 failed, 397 passed in 7.53s | failing only under the mutant: 1 {'TypeError': 1} ['tests/unit/test_tunable_reweight.py::test_tunable_reweight_recovered_cases']
  comlab tests naming INJECTOR_HISTORY (a DTCLab tag the table does not map): 0
  ```
- Probe F-P4-6 (base):
  ```
  ORIGINAL copy: 5 failed, 398 passed in 7.39s | MUTANT F-P4-6: 5 failed, 398 passed in 7.33s | failing only under the mutant: 0 {} []
  ```

## VERIFICATION GATE

- Verdict: `CLEAN`
- Step 1 (`F-P4-2.py`):
  ```
  ORIGINAL copy: 5 failed, 401 passed in 7.28s | MUTANT F-P4-2: 7 failed, 399 passed in 7.65s | failing only under the mutant: 2 {'TypeError': 2} ['tests/unit/test_t_aud_739_router_guards.py::test_unmapped_routing_tag_is_neutral', 'tests/unit/test_tunable_reweight.py::test_tunable_reweight_recovered_cases']
  comlab tests naming INJECTOR_HISTORY (a DTCLab tag the table does not map): 0
  ```
  - Pass: `failing only under the mutant: 2` (>= 1) and names `tests/unit/test_t_aud_739_router_guards.py::test_unmapped_routing_tag_is_neutral`.
  - Failing line under mutant: `_discriminator_families` (`mapping["family"]` raises `TypeError` when the `is not None` guard is disabled by `or True`).
- Step 2 (`F-P4-6.py`):
  ```
  ORIGINAL copy: 5 failed, 401 passed in 7.47s | MUTANT F-P4-6: 7 failed, 399 passed in 7.79s | failing only under the mutant: 2 {'?': 2} ['tests/unit/test_t_aud_739_router_guards.py::test_discriminator_lift_cap_does_not_outrank_one_point_zero_winner', 'tests/unit/test_t_aud_739_router_guards.py::test_discriminator_lift_caps_score_at_one']
  ```
  - Pass: `failing only under the mutant: 2` (>= 1) and names both tests in `tests/unit/test_t_aud_739_router_guards.py`.
  - Failing assertions under mutant: `assert captured[0][0]["score"] == 1.0` and `assert lifted["score"] == 1.0` (both observe `1.05` instead of `1.0` under the `5.0` cap mutant).
- Step 3 (`labs/comlab` pytest `registry tests`):
  ```
  1094 passed, 5 skipped in 11.04s
  ```
  - Pass: `1094 passed, 5 skipped`, 0 failed, 0 errors (`labs/comlab/registry/docs/case_library.html` restored via `git restore`).
- Static checks on `labs/comlab/tests/unit/test_t_aud_739_router_guards.py`:
  - `py_compile`: exit 0
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)
- Step 4 (`git diff HEAD --stat` + `git status --porcelain`): verified after writing RESULT; only the three authorized files in `### Files to touch ###` are created, and `fault_atlas_router.py` is untouched.

## CODE REVIEW

- Scope (BLOCKING): PASS — only `labs/comlab/tests/unit/test_t_aud_739_router_guards.py`, the progress note, and the RESULT are created. `fault_atlas_router.py` is untouched (R3).
- Contracts (BLOCKING): PASS — tests exercise `FaultAtlasRouter.route()` via the real shim builder (`registry.integration_shim`), reusing the existing test harness helpers from `test_t_aud_364_router_ceiling.py`.
- Provenance (BLOCKING): PASS — no production numeric literals added; test inputs (`0.95`, `1.0`, `INJECTOR_HISTORY`) directly exercise `tag_discriminator.yaml` (`discriminator_weight: 0.10`, unmapped tag) and the 1.0 cap in `fault_atlas_router.py:459`.
- Boundaries (BLOCKING): PASS — no cross-lab imports; unit test stays inside `labs/comlab/tests/unit/`.
- Tests: PASS — no network, no live app, deterministic, 3/3 pass in 0.47s.
- Structural craft: PASS — concise, typed, `from __future__ import annotations`, passes `ruff` and `pyright` with 0 errors.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:54:40Z | 2026-12-13T22:57:24Z | 2.7 | ABSENT |
