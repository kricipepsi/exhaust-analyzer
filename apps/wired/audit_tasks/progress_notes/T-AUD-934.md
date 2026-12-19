# T-AUD-934 progress note

## Baseline

Start clock (UTC): `2026-12-19T00:26:03Z`.

- `git status --porcelain`: empty
- `git branch --show-current`: `agy/T-AUD-934` (expected per lane rules; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `git rev-parse --short HEAD` (`BASE`): `cb48606d`
- Preconditions: `checked` (no `MISSING` line)
- Python import check (`PYTHONPATH=$PWD\labs\gaslab`): `gaslab.__file__` -> `C:\4DApp\.agy\T-AUD-934\labs\gaslab\gaslab\__init__.py`
- Verification Step 1 (BASE): `1 passed, 7 deselected in 0.44s`
- Verification Step 2 (BASE): `601 passed, 1 skipped, 4 deselected in 24.89s`
- Verification Step 3 (BASE): `Accuracy Cases: 122/274 passed (44.53%)`

## Readiness

(a) Starting state matches the task: clean tree, branch `agy/T-AUD-934` (per lane rules), BASE `cb48606d`, preconditions `checked`, and BASE Verification steps 1-3 match authoring (`1 passed, 7 deselected`, `601 passed, 1 skipped, 4 deselected`, `Accuracy Cases: 122/274 passed (44.53%)`).
(b) The four R1 pairs currently sit unresolved in `gate_exposed_t_aud_934` in `labs/gaslab/tests/unit/test_validators.py::test_collision_audit_no_unresolved_overlaps` because `audits.find_uncovered_overlaps` finds their six-gas overlap with specificity ratio >= 0.95 and no mutually exclusive DNA or RPM-state gate.
(c) Independently derived decisive expected outcomes:
  - No (A) ontology `differentiator_edges` entry separates any of the four pairs under `audits._separated` (all five states operate at `STABILIZED_IDLE`, `egr_equipped=true` does not exclude the four partner faults, and `physical_check` edges never filter).
  - `("COOLANT_LEAK_INTERNAL", "EGR_STUCK_OPEN")` -> (B): `rule_engine._definitive_match` coolant intrusion rule (priority 87: `co2 <= 12.0`, `hc >= 200.0`, `block_test_passed=True`) fires before bound matching; when `block_test_passed=False`, `rule_engine._matching_fault_candidates` skips `COOLANT_LEAK_INTERNAL`, so `EGR_STUCK_OPEN` wins (`egr_equipped=True`).
  - `("EGR_STUCK_OPEN", "IGNITION_MISFIRE")` -> (B): `rule_engine._definitive_match` masking rule (priority 85: `hc > 1000`, `o2 > 3.0`, `nox < 50`, `co <= 2.6`) fires before bound matching across the overlap interior (`EGR_STUCK_OPEN` `co.max == 2.5 <= 2.6`), matching the existing `REASONING_RESOLVED` pattern for `("IGNITION_MISFIRE", "INCOMPLETE_COMBUSTION")`.
  - `("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION")` -> (C): stays in `gate_exposed_t_aud_934`; no definitive rule or co-survival resolver separates them across `co in [0.5, 2.5]` with `o2 <= 2.0`, and `06b_fault_atlas_valvetrain_egr_combustion.md` does not state 2500 RPM or gas-boundary separation for `INCOMPLETE_COMBUSTION` against `EGR_STUCK_OPEN`.
  - `("EGR_STUCK_OPEN", "RICH_MISFIRE")` -> (C): stays in `gate_exposed_t_aud_934`; while collision rule and `resolution._resolve_egr_rich_misfire_cosurvival` cover `co > 0.5` with `o2 > 2.0` / `hc > 1000`, the `co == 0.5` face and `hc <= 1000` (`rich_ndir_hc_min`) sub-region remain open without wiki-backed 2500 RPM behaviour for `RICH_MISFIRE`.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: Classify each of the four `EGR_STUCK_OPEN` pairs in `gate_exposed_t_aud_934` as (A), (B), or (C) per R2, move the two (B) pairs (`COOLANT_LEAK_INTERNAL` and `IGNITION_MISFIRE`) to `REASONING_RESOLVED` in `test_validators.py` with new overlap-reading tests in `test_t_aud_934_pair_resolution.py`, and keep the two (C) pairs (`INCOMPLETE_COMBUSTION` and `RICH_MISFIRE`) in `gate_exposed_t_aud_934` with wiki quotes and research questions in `RESULT_T-AUD-934.md`. Decisive check: `test_collision_audit_no_unresolved_overlaps` passes (`1 passed, 7 deselected`), the full gaslab suite passes with the new tests added (`601 + NEW passed`), and `v7/run_suite.py` reports its `Accuracy Cases` line cleanly.

## Assumptions worked past

- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` is left untouched because none of the four pairs qualifies for outcome (A) under `audits._separated` and signature box bounds are out of scope.
- For `("EGR_STUCK_OPEN", "IGNITION_MISFIRE")`, strict inequality boundaries (`hc == 1000`, `o2 == 3.0`, `nox == 50`) behave identically to the already-accepted `REASONING_RESOLVED` entry `("IGNITION_MISFIRE", "INCOMPLETE_COMBUSTION")`, so (B) applies consistently.

## Implementation

- `labs/gaslab/tests/unit/test_validators.py`: added `("COOLANT_LEAK_INTERNAL", "EGR_STUCK_OPEN")` and `("EGR_STUCK_OPEN", "IGNITION_MISFIRE")` to `REASONING_RESOLVED` with comments citing `rule_engine._definitive_match` / `rule_engine._matching_fault_candidates` conditions, and removed both from `gate_exposed_t_aud_934`. Left `("EGR_STUCK_OPEN", "INCOMPLETE_COMBUSTION")`, `("EGR_STUCK_OPEN", "RICH_MISFIRE")`, and the other slices' three pairs unchanged.
- `labs/gaslab/tests/unit/test_t_aud_934_pair_resolution.py`: added 4 unit tests feeding overlap readings (asserted inside both boxes and `SampleValidity.VALID`) into `classify()` for both (B) pairs:
  1. `test_coolant_leak_vs_egr_stuck_open_overlap_decided_by_block_test` (`block_test_passed=True` -> `COOLANT_LEAK_INTERNAL`, `False` -> `EGR_STUCK_OPEN`).
  2. `test_egr_stuck_open_vs_ignition_misfire_overlap_decided_by_masking_rule` (ungated CO band overlap -> `IGNITION_MISFIRE`).
  3. `test_egr_stuck_open_vs_ignition_misfire_high_co_with_normalising_2500_still_masking` (gated CO band `1.5 %` + normalising 2500 RPM reading -> `IGNITION_MISFIRE`).
  4. `test_egr_stuck_open_below_masking_thresholds_resolves_to_egr` (below masking thresholds -> `EGR_STUCK_OPEN`).
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: unchanged (no pair qualifies for outcome (A)).

## VERIFICATION GATE

Run from `C:\4DApp\.agy\T-AUD-934` with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=$PWD\labs\gaslab`, `PY=C:/4DApp/.venv/Scripts/python.exe`:

1. Collision audit (`pytest -p no:cacheprovider -q tests/unit/test_validators.py -k collision_audit`):
   - Base: `1 passed, 7 deselected in 0.44s`
   - After: `1 passed, 7 deselected in 0.47s` — **PASS**
2. Full gaslab suite (`pytest -p no:cacheprovider -q` in `labs/gaslab`):
   - Base: `601 passed, 1 skipped, 4 deselected in 24.89s`
   - After: `605 passed, 1 skipped, 4 deselected in 27.39s` (base + 4 NEW, 0 failed, 0 errors) — **PASS**
3. v7 suite (`v7/run_suite.py` in `apps/wired`):
   - Base: `Accuracy Cases: 122/274 passed (44.53%)`
   - After: `Accuracy Cases: 122/274 passed (44.53%)` — **PASS** (reported, unchanged)
4. Static checks on touched `.py` files (`test_validators.py`, `test_t_aud_934_pair_resolution.py`):
   - `py_compile`: exit 0 — **PASS**
   - `py -m ruff check`: `All checks passed!` — **PASS**
   - `py -m ruff check --select S`: only `S101` (`assert` in pytest test files), 0 security issues — **PASS**
   - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` — **PASS**
5. `git status --porcelain`: checked as final step; only authorised paths in `### Files to touch ###` (no commit run per lane rules; Cowork commits on promotion).

## CODE REVIEW

- Scope (BLOCKING): Only `labs/gaslab/tests/unit/test_validators.py` (`REASONING_RESOLVED` and `gate_exposed_t_aud_934`), `labs/gaslab/tests/unit/test_t_aud_934_pair_resolution.py`, and the progress note / RESULT files were touched. Other slices' pairs in `gate_exposed_t_aud_934`, all signature boxes, and `PROGRESS.md` are untouched.
- Contracts & Provenance (BLOCKING): No production code or domain numbers invented; every reasoning path cites existing `rule_engine.py` functions/conditions, and every (C) pair quotes the lab wiki with exact `file:line`.
- Boundaries (BLOCKING): No cross-lab imports; pure `gaslab` unit tests.
- Tests: All 4 new tests assert both-box membership (`_signature_matches`) and `SampleValidity.VALID` before asserting `classify()` outcomes; no network.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + edit + verify | 2026-12-19T00:26:03Z | 2026-12-19T00:30:18Z | 4.3 | ABSENT (CLI session does not expose context %) |
