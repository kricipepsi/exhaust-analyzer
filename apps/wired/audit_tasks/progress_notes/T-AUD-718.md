# T-AUD-718 — COMLab BDD orphans (slice A: lines 172–250)

## Baseline (`0af4a30d`)

- Branch: `agy/T-AUD-718` (worktree of `C:/4DApp/repo`, expected per lane rules)
- `git status --porcelain`: empty
- Preconditions: `checked` (`labs/comlab/docs/COMLab_BDD.md` and `audit/scratch/D2/d2_bdd_trace.py` present)
- UTC start: `2026-12-14T08:46:31Z`

### Verification step 1 baseline (`d2_bdd_trace.py comlab`)

```text
ORPHAN    COMLab_BDD.md:58 'An air-metering strategy inconsistent with its sensors is reje
ORPHAN    COMLab_BDD.md:64 'A downstream trim role without a downstream sensor is rejected
ORPHAN    COMLab_BDD.md:98 'A non-start engine does not abort on missing gas data' keys=['
ORPHAN    COMLab_BDD.md:130 'Unread symptom fields route nothing' keys=['route_symptom({})
ORPHAN    COMLab_BDD.md:172 'A rule not targeting the resolved horizon is pruned' keys=['p
ORPHAN    COMLab_BDD.md:178 'The same request always produces the same verdict' keys=['twi
ORPHAN    COMLab_BDD.md:183 'No rule clearing the confidence floor yields no fault' keys=[
ORPHAN    COMLab_BDD.md:188 'A POA chemistry state injects the POA routing tag' keys=['POA
ORPHAN    COMLab_BDD.md:225 'Every registry fault has a KG node and vice versa' keys=['glo
ORPHAN    COMLab_BDD.md:231 'A duplicate fault_id across KG files fails at boot' keys=['du
ORPHAN    COMLab_BDD.md:243 'Runtime runner-ups and editor-curated siblings are merged' ke
ORPHAN    COMLab_BDD.md:250 'An editor-curated sibling that did not fire has no score' key
ORPHAN    COMLab_BDD.md:262 'A second operating point promotes the delta-matched family' k
ORPHAN    COMLab_BDD.md:268 'Without a second frame the path is single-point' keys=['SINGL
ORPHAN    COMLab_BDD.md:292 'VE evidence is gated to valid cross-checks' keys=['FAULT_MAF_
ORPHAN    COMLab_BDD.md:297 'Trim evidence is suppressed outside closed loop' keys=['OL_FA
ORPHAN    COMLab_BDD.md:302 'Trim analytics blocked upstream are not used' keys=['trim_ana
ORPHAN    COMLab_BDD.md:314 'Railed sensors with broken bank symmetry flag an ECU hardware
ORPHAN    COMLab_BDD.md:321 'Plausible sensor values report no ECU hardware fault' keys=['
ORPHAN    COMLab_BDD.md:339 'A legacy car without a scanner degrades to gas-dominant' keys
```

## Readiness challenge

- (a) Starting state matches task: `git status --porcelain` is clean on worktree branch `agy/T-AUD-718` at `0af4a30d`, both precondition files exist, and Verification step 1 reports all 8 in-scope scenarios (:172, :178, :183, :188, :225, :231, :243, :250) as `ORPHAN`.
- (b) Test fails for intended reason: Verification step 1 currently emits `ORPHAN` for all 8 in-scope scenarios because 7 describe retired v1 triage/KG code paths deleted in T-AUD-148/163/167/170/171/172/173 (ADR-0012) and 1 (:178 determinism) has no unit test containing trace key `"twice"`.
- (c) Independently derived decisive expected value compared with test: auditing `labs/comlab/comlab/core/fault_atlas_router.py`, `labs/comlab/registry/integration_shim.py`, and `labs/comlab/docs/adr/ADR-0012_retire_the_v1_triage_path.md` confirms exactly 1 live scenario (:178 — `FaultAtlasRouter.route()` deterministically returns the same `fault_code` and `confidence_score` across two calls on a fixed request) and 7 retired v1 scenarios (:172, :183, :188, :225, :231, :243, :250).
- (d) No contradiction or missing decision prevents implementation: R1–R4 and `d2_bdd_trace.py` unambiguously specify testing live scenarios in `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py` with their trace keys and deleting retired scenarios from `COMLab_BDD.md`.
- (e) Teach-back: We will add a determinism unit test for scenario :178 in `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py` (pointing the Feature's `*Tests:` line to it) and retire the 7 dead v1/KG scenarios (:172, :183, :188, :225, :231, :243, :250) from `labs/comlab/docs/COMLab_BDD.md`. The decisive check is `d2_bdd_trace.py comlab` reporting zero `ORPHAN` lines for those 8 scenarios and the COMLab pytest suite passing with the new test(s) included.

### Assumptions worked past

- On `COMLab_BDD.md:169`, updating the Feature's `*Tests:` list to replace the deleted `unit/test_fault_atlas_router_registry_select.py` with `unit/test_t_aud_718_bdd_orphans.py` (keeping `unit/test_fault_atlas_router.py` and `e2e/test_real_routing.py`) satisfies R1 ("point the scenario's test reference at that file") and eliminates `MISSING_MODULES` on line 178.
- On `COMLab_BDD.md:239-254` (`## Feature: Differential siblings panel`), both scenarios (:243 and :250) are retired; removing the empty `gherkin` fence leaves a brief retirement note under the heading so no orphan scenario or empty code block remains.

## Scenario audit (8 in-scope scenarios, COMLab_BDD.md:172-250)

1. `:172` `A rule not targeting the resolved horizon is pruned` — **retired**: v1 `execute_triage_loop`, `target_horizons`, and `global_fault_registry.json` deleted in T-AUD-163 / T-AUD-171 (ADR-0012); `unit/test_fault_atlas_router_registry_select.py` deleted in T-AUD-148; v2 shim has no horizon-list gate (`labs/comlab/registry/integration_shim.py:165`).
2. `:178` `The same request always produces the same verdict` — **tested**: `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py::test_same_request_run_twice_produces_same_verdict` (trace key `"twice"`). Feature `*Tests:` line updated to reference `unit/test_t_aud_718_bdd_orphans.py`.
3. `:183` `No rule clearing the confidence floor yields no fault` — **retired**: v1 `MIN_CONFIDENCE_THRESHOLD = 0.70` and `execute_triage_loop` retired in T-AUD-163 / T-AUD-167 (`95123b38`) / ADR-0012; v2 abstains on `ABSTAIN_FLOOR = 0.80` instead of emitting `no_fault` / `OPTIMAL_HEALTH`.
4. `:188` `A POA chemistry state injects the POA routing tag` — **retired**: v1 `execute_triage_loop` `POA_SIGNATURE` -> `POA_HISTORY` routing-tag injection deleted in T-AUD-163 (`471180d1`); neither `fault_atlas_router.py` nor `integration_shim.py` appends `POA_HISTORY` to routing tags.
5. `:225` `Every registry fault has a KG node and vice versa` — **retired**: v1 `global_fault_registry.json`, `comlab/core/fault_atlas_kg.py`, `comlab/config/kg/`, `unit/test_fault_atlas_kg.py`, and `e2e/test_kg_registry_consistency.py` deleted in T-AUD-171 / T-AUD-172 / T-AUD-173 (ADR-0012).
6. `:231` `A duplicate fault_id across KG files fails at boot` — **retired**: v1 KG loader `comlab/core/fault_atlas_kg.py`, `comlab/config/kg/`, `unit/test_fault_atlas_kg.py`, and `unit/test_kg_schema.py` deleted in T-AUD-172 / T-AUD-173 (ADR-0012).
7. `:243` `Runtime runner-ups and editor-curated siblings are merged` — **retired**: v1 `_merge_differential_siblings` and KG `editor_curated` siblings deleted in T-AUD-163 (`471180d1`), T-AUD-170, T-AUD-172, T-AUD-173; v2 only emits `source="runtime"` siblings via `_build_v2_differential_siblings`.
8. `:250` `An editor-curated sibling that did not fire has no score` — **retired**: v1 KG `editor_curated` siblings and `_merge_differential_siblings` deleted in T-AUD-163 (`471180d1`), T-AUD-170, T-AUD-172, T-AUD-173.

## R4 mutation check

- Test: `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py::test_same_request_run_twice_produces_same_verdict`
- Mutation tried: changed `assert first.diagnostic_verdict.fault_code == second.diagnostic_verdict.fault_code` to `assert first.diagnostic_verdict.fault_code == "MUTATED_FAULT_CODE"`.
- Observed failure: `FAILED tests/unit/test_t_aud_718_bdd_orphans.py::test_same_request_run_twice_produces_same_verdict` — `AssertionError: assert 'MF-001' == 'MUTATED_FAULT_CODE'` (exit code 1).
- Restored original assertion; test passes on BASE.

## VERIFICATION GATE

- Verdict: `CLEAN`
- Step 1 (`d2_bdd_trace.py comlab`): 0 `ORPHAN` lines for all 8 in-scope scenarios (:172–:250); `:178` (now `:172`) reports `COVERED` via `unit/test_t_aud_718_bdd_orphans.py:97::test_same_request_run_twice_produces_same_verdict`; total `scenarios=33 orphans=12` (down from 20 orphans).
- Step 2 (`pytest -p no:cacheprovider -q registry tests` from `labs/comlab` with `PYTHONPATH=<worktree>/labs/comlab`): `1101 passed, 5 skipped in 8.22s` (exit code 0). `labs/comlab/registry/docs/case_library.html` restored.
- Static checks on `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py`: `py_compile` exit 0; `ruff check` exit 0 (`All checks passed!`); `ruff check --select S` only pytest `S101` (`assert`) lines, 0 other findings; `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` 0 errors, 0 warnings.
- Step 3 (`git status --porcelain` / `git diff HEAD --stat`): only the 4 authorised paths of `### Files to touch ###`.

## CODE REVIEW

- Axis 1 (Scope — BLOCKING): PASS. Only `labs/comlab/docs/COMLab_BDD.md` (the 8 in-scope scenarios and line 169 `*Tests:` reference), `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py`, progress note, and RESULT were touched. Out-of-scope scenarios (:58, :64, :98, :130, :262–:339) untouched.
- Axis 2 (Contracts — BLOCKING): PASS. No production schema or payload fields added or modified.
- Axis 3 (Provenance — BLOCKING): PASS. No production boundary literals added; test uses fixed synthetic input values only.
- Axis 4 (Boundaries — BLOCKING): PASS. Test imports only `comlab.*` inside `labs/comlab/`; no cross-lab imports.
- Axis 5 (Tests): PASS. Unit test is offline, deterministic, exercises real `LabPipelineAggregator.process()`, and passes R4 mutation verification.
- Axis 6 (Structural craft — WARNING): PASS. Matches neighbour unit test conventions (`from __future__ import annotations`, full type annotations, clean ruff/pyright).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-14T08:46:31Z | 2026-12-14T08:50:32Z | 4.02 | ABSENT |
