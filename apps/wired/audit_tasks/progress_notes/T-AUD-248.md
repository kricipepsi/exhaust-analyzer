# T-AUD-248 — VPWR gate reaches v2 routing

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-248` (expected per `T-AUD-248.go.txt` lane rule in place of `fix/T-AUD-248`), `HEAD` `7045a71f0d91dfa01f303170f6bf6f9439e671a4`, `git status --porcelain` empty, `grep -c "_vpwr_gate" labs/comlab/registry/integration_shim.py` is `0`, preconditions all present (`checked`), and baseline step 2 prints P1 (`373 passed` in COMLab `tests`; `585 passed, 5 skipped, 4 deselected` in `registry/tests` with `test_render_case_library.py` deselected).
(b) test fails for intended reason: before any edit, `mock_obd_lab.sensor_biased_high()` with `control_module_voltage_v = 11.0` and `enable_vpwr_gate=True` sets `o2_sensor_bias_verdict=None` but still routes to `fault_code="SF-002"` because `integration_shim.py` has no `_vpwr_gate` check, so the first R4 test (`not fault_code.startswith("SF-")`) will fail for the missing routing gate.
(c) independently derived decisive expected value compared with test: `perception_contradiction.detect` (`labs/comlab/comlab/core/perception_contradiction.py:198-212`) adds `QUALIFIER_RAIL_OUT_OF_BAND` (`"RAIL_OUT_OF_BAND"`) iff `enable_vpwr_gate` is True and `control_module_voltage_v` is present and `< 12.0` or `> 15.0`. Pruning `FaultFamily.SENSOR_FAULT` rules when `"RAIL_OUT_OF_BAND"` is in `perception_result.qualifiers` prevents `SF-*` routing at 11.0 V with gate on, leaves 11.0 V with gate off at `SF-002` (P4), leaves 13.5 V unchanged (`SF-002`), raises COMLab `tests` from 373 to `376 passed` (P3), and makes the three R4 tests pass (`3 passed`, P2).
(d) no contradiction or missing decision prevents implementation: R1-R4, `integration_shim.py`, `perception_contradiction.py`, and `test_real_routing.py` are consistent and complete; worktree branch/commit rules are governed by `T-AUD-248.go.txt`.
(e) teach-back: Add `_QUALIFIER_RAIL_OUT_OF_BAND` and `_vpwr_gate(rule, payload)` to `labs/comlab/registry/integration_shim.py` and prune `FaultFamily.SENSOR_FAULT` rules in `route_case_with_diagnostics` using `_PRUNE_REASON_FAMILY_GATE` and `_GATING_KEY_VPWR`, then add the three `@pytest.mark.e2e` tests (`vpwr` and `routing`) in `labs/comlab/tests/e2e/test_real_routing.py`. Decisive check is step 1 printing P2 (`3 passed`), step 2 printing P3 (`376 passed`; `585 passed, 5 skipped, 4 deselected`), step 3 printing `All checks passed!`, and the `_vpwr_gate -> False` mutation check failing the first R4 test.

## Assumptions worked past
- Lane rule (`T-AUD-248.go.txt`): working branch is `agy/T-AUD-248` rather than `fix/T-AUD-248`; no `git commit`, `git push`, `git switch`, or `git checkout` will be executed (Cowork commits on promotion).
- Shell steps run via `/tmp/T-AUD-248_stepN.sh` scripts in Git Bash with `/usr/bin/timeout` (avoiding Windows `system32\timeout.exe` and `bash -c`).

## Baseline R4 fault codes (measured pre-edit)
Measured on `mock_obd_lab.sensor_biased_high()` via `LabPipelineAggregator(enable_vpwr_gate=...).process(...)`:
- `control_module_voltage_v = 11.0`, `enable_vpwr_gate = True`: `fault_code = "SF-002"`, `o2_sensor_bias_verdict = None` (matches P4)
- `control_module_voltage_v = 11.0`, `enable_vpwr_gate = False`: `fault_code = "SF-002"`, `o2_sensor_bias_verdict = "O2_SENSOR_BIASED_LOW"` (matches P4)
- `control_module_voltage_v = 13.5`, `enable_vpwr_gate = True`: `fault_code = "SF-002"`, `o2_sensor_bias_verdict = "O2_SENSOR_BIASED_LOW"`
- `control_module_voltage_v = 13.5`, `enable_vpwr_gate = False`: `fault_code = "SF-002"`, `o2_sensor_bias_verdict = "O2_SENSOR_BIASED_LOW"` (13.5 V baseline routes to `SF-002`, an `SF-*` code, and gate-on matches gate-off)

## Plan

### Files to modify/create
1. `labs/comlab/registry/integration_shim.py` (MODIFY: R1, R2)
2. `labs/comlab/tests/e2e/test_real_routing.py` (MODIFY: R4)
3. `apps/wired/audit_tasks/progress_notes/T-AUD-248.md` (UPDATE: verification, review, mutation check, time)
4. `apps/wired/audit_tasks/results/RESULT_T-AUD-248.md` (CREATE)

### R1–R4 implementation design
- **R1 (`labs/comlab/registry/integration_shim.py`):**
  - Beside `_GATING_KEY_GDI` (line 181), add:
    - `_GATING_KEY_VPWR: str = "control_module_voltage_v:out_of_band"`
    - `_QUALIFIER_RAIL_OUT_OF_BAND: str = "RAIL_OUT_OF_BAND"  # mirrors comlab/core/perception_contradiction.py:45`
  - Next to `_hardware_gate` (around line 1246), add:
    - Signature & return type: `def _vpwr_gate(rule: Rule, payload: dict[str, Any]) -> bool:` (raises no exceptions).
    - Docstring cites wiki `08_scoring_to_fusion_rework.md:101` (`T-COMV2-VPWR-GATE-1`, `"suppress sensor-fault routing on bad rail"`) and `02_lab_input_contract.md:142`.
    - No import from `comlab.core` (keeps shim import firewall).
    - Boundary handling:
      1. If `rule.fault_family is not FaultFamily.SENSOR_FAULT`: return `False`.
      2. `pr = payload.get("perception_result")`; if `pr is None`: return `False`.
      3. Read `qualifiers` via `getattr(pr, "qualifiers", None)` when `hasattr(pr, "qualifiers")`, else `pr.get("qualifiers")` when `isinstance(pr, dict)`, else return `False`.
      4. If `not qualifiers` or `isinstance(qualifiers, (str, bytes))`: return `False` (prevents substring false positives on a bare string).
      5. Check `_QUALIFIER_RAIL_OUT_OF_BAND in qualifiers` inside `try ... except TypeError` returning `False` on non-iterable malformed values.
- **R2 (`labs/comlab/registry/integration_shim.py`):**
  - In `FaultAtlasShimRouter.route_case_with_diagnostics`, directly after the `if _hardware_gate(rule, payload): ... continue` block (lines 1452-1460), add:
    ```python
    if _vpwr_gate(rule, payload):
        pruned_rules.append(
            {
                "rule_id": rule.rule_id,
                "prune_reason": _PRUNE_REASON_FAMILY_GATE,
                "failed_gating_key": _GATING_KEY_VPWR,
            }
        )
        continue
    ```
  - Reuses `_PRUNE_REASON_FAMILY_GATE` (`"family_gate"`), which `fault_atlas_router.py:336-341` and `_prune_event_buckets` already consume.
- **R3 (Unchanged):**
  - No edits to `perception_contradiction.py`, `registry/rules/*.json`, `lab_pipeline_aggregator.py`, `enable_vpwr_gate` default (`False`), or the `12.0` / `15.0` V bounds.
- **R4 (`labs/comlab/tests/e2e/test_real_routing.py`):**
  - Add three `@pytest.mark.e2e` tests whose names contain `vpwr` and `routing`, using `_make_request` and `mock_obd_lab.sensor_biased_high()`:
    1. `test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing`: `control_module_voltage_v = 11.0`, `enable_vpwr_gate=True` -> `assert not result.diagnostic_verdict.fault_code.startswith("SF-")`
    2. `test_vpwr_gate_off_low_rail_preserves_sf_routing`: `control_module_voltage_v = 11.0`, `enable_vpwr_gate=False` -> `assert result.diagnostic_verdict.fault_code == "SF-002"`
    3. `test_vpwr_gate_on_in_band_rail_matches_gate_off_routing`: `control_module_voltage_v = 13.5`, compare `LabPipelineAggregator(enable_vpwr_gate=True)` vs `LabPipelineAggregator(enable_vpwr_gate=False)` -> `assert gate_on.diagnostic_verdict.fault_code == gate_off.diagnostic_verdict.fault_code`

### Choices and alternatives
- **Option taken (R1):** Local `_QUALIFIER_RAIL_OUT_OF_BAND` mirror constant + `getattr`/`.get` read on `perception_result.qualifiers`. **Rejected:** Importing `QUALIFIER_RAIL_OUT_OF_BAND` from `comlab.core.perception_contradiction` (violates the shim's import firewall and R1).
- **Option taken (R2):** Family-level prune of `FaultFamily.SENSOR_FAULT` in `route_case_with_diagnostics` keyed on `RAIL_OUT_OF_BAND`, reusing `_PRUNE_REASON_FAMILY_GATE`. **Rejected:** Modifying `perception_contradiction.py`, rule weights/JSON, or `_PRUNE_REASON_HARDWARE_GATE` (violates R2/R3).
- **Option taken (R4 test 3):** Assert `gate_on.diagnostic_verdict.fault_code == gate_off.diagnostic_verdict.fault_code` at 13.5 V. **Rejected:** Asserting only a hardcoded `"SF-002"` without checking equivalence against gate-off (R4 explicitly specifies equivalence to gate-off at 13.5 V).

### Gate analysis (`_vpwr_gate`)
- **Population checked on (pre-edit):** `mock_obd_lab.sensor_biased_high()` at `11.0 V` and `13.5 V` (`enable_vpwr_gate` False and True) via `LabPipelineAggregator.process`.
- **Population run over (post-edit):** All rules in `FaultAtlasShimRouter._rules` during routing, verified by:
  - Step 1: `cd labs/comlab && $PY -m pytest -p no:cacheprovider -q tests/e2e/test_real_routing.py -k "vpwr and routing" | tail -1` (3 new tests)
  - Step 2: `cd labs/comlab && $PY -m pytest -p no:cacheprovider -q tests | tail -1` (376 tests) and `$PY -m pytest -p no:cacheprovider -q registry/tests --deselect registry/tests/test_render_case_library.py | tail -1` (585 passed, 5 skipped, 4 deselected)
  - Step 3: `ruff.exe check --no-cache labs/comlab/registry/integration_shim.py labs/comlab/tests/e2e/test_real_routing.py`
- **False pass:** If `11.0 V` failed to route to `SF-*` even without `_vpwr_gate` (disproved by P4 baseline `SF-002` and caught by the `_vpwr_gate -> False` mutation check), or if `_QUALIFIER_RAIL_OUT_OF_BAND` diverged from `perception_contradiction.py:45` (tested end-to-end through `LabPipelineAggregator`).
- **False fail:** If any non-`SENSOR_FAULT` rule were pruned when `RAIL_OUT_OF_BAND` is set (prevented by `rule.fault_family is not FaultFamily.SENSOR_FAULT` guard), or if any existing test set `enable_vpwr_gate=True` + out-of-band voltage expecting `SF-*` (checked across both full suites in step 2).
- **Step ordering / state effects:**
  1. Red gate: add R4 tests to `test_real_routing.py` and run step 1 (expect 1 fail, 2 pass before edit).
  2. Edit `integration_shim.py` (R1, R2), run `py_compile`, `ruff check`, `ruff check --select S`, and `pyright`.
  3. Mutation check: temporarily set `_vpwr_gate` to return `False`, run step 1 (expect first R4 test to fail), restore `_vpwr_gate`.
  4. Final verification: run Verification steps 1, 2, 3 in order (writing nothing after step 3 except the progress note update and `RESULT_T-AUD-248.md`).

## Time
phase | start (UTC) | end (UTC) | minutes | context at end
---|---|---|---|---
plan | 2026-12-08T01:28:48Z | 2026-12-08T01:30:02Z | 1.2 | ABSENT
implement | 2026-12-08T01:31:46Z | 2026-12-08T01:33:26Z | 1.7 | ABSENT

## Pre-edit baseline & red gate
- **Pre-edit baseline (`### Verification ###` step 2, P1):**
  - `labs/comlab/tests`: `373 passed in 10.01s`
  - `labs/comlab/registry/tests --deselect registry/tests/test_render_case_library.py`: `585 passed, 5 skipped, 4 deselected in 2.74s`
- **Red gate (R4 tests added before editing `integration_shim.py`, step 1):**
  - `1 failed, 4 passed in 0.80s`
  - Failed: `tests/e2e/test_real_routing.py::test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing` (`AssertionError: assert not True`, `'SF-002'.startswith('SF-')`)

## Mutation check (criterion 4)
- Temporarily forced `_vpwr_gate` to return `False` and ran `tests/e2e/test_real_routing.py::test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing`:
  - Result: `1 failed in 0.68s`
  - Assertion output line: `E        +    where <built-in method startswith of str object at 0x000002AC1F5AF3F0> = 'SF-002'.startswith` (full `DiagnosticVerdict(..., fault_code='SF-002', ...)` failed the `not fault_code.startswith("SF-")` assertion).
- Restored `_vpwr_gate` before final verification.

## VERIFICATION GATE
- **Verdict:** `CLEAN` (all in-scope `### Verification ###` gates passed; repo-wide pre-existing R0-2 isolation violations and test-file `S101`/root-pyright path diagnostics noted below).
- **Step 1 (`tests/e2e/test_real_routing.py -k "vpwr and routing"`):** `5 passed in 0.73s` (P2 per C1: 2 existing VPWR tests + 3 new R4 routing tests).
- **Step 2 (`tests` and `registry/tests --deselect registry/tests/test_render_case_library.py`):**
  - `tests`: `376 passed in 10.03s` (P3: +3 R4 tests from 373 baseline).
  - `registry/tests`: `585 passed, 5 skipped, 4 deselected in 2.71s` (P3: unchanged from baseline).
- **Step 3 (`ruff.exe check --no-cache` + `git status --porcelain`):**
  - `ruff`: `All checks passed!`
  - `git status --porcelain`: `M labs/comlab/registry/integration_shim.py`, `M labs/comlab/tests/e2e/test_real_routing.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-248.md` (before creating `RESULT_T-AUD-248.md`; Cowork commits on promotion per lane rules).
- **Task-end supplementary checks (run prior to final Verification):**
  - `py_compile`: exit 0 on both touched `.py` files.
  - `ruff check --select S labs/comlab/registry/integration_shim.py`: `All checks passed!` (on `test_real_routing.py`, `--select S` reports 5 `S101` `assert` items on pytest assertions, lines 49, 65, 79, 93, 108).
  - `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/registry/integration_shim.py`: `0 errors, 0 warnings, 0 informations` (on `test_real_routing.py` from repo root, 3 pre-existing `tests.fixtures` path-resolution errors at line 11).
  - Deployed-layout import sanity (`from wired import diagnose`): `import_ok`.
  - Lab isolation (`audit/tools/isolation.py`): `violations: 4` (4 pre-existing R0-2 lines in `test_abstain_margin_002.py` and `test_tunable_reweight.py`; 0 new violations).
  - `audit/tools/baseline.sh`: `NOT RUN` (task specifies COMLab `tests` and `registry/tests` in step 2).

## CODE REVIEW
1. **Scope (PASS):** Only `labs/comlab/registry/integration_shim.py` (R1, R2) and `labs/comlab/tests/e2e/test_real_routing.py` (R4) were modified, plus the progress note and RESULT file. R3 invariants preserved (`perception_contradiction.py`, rules JSON, `lab_pipeline_aggregator.py`, `enable_vpwr_gate=False` default, and `12.0`/`15.0` V bounds untouched).
2. **Contracts (PASS):** `_vpwr_gate` checks `rule.fault_family is FaultFamily.SENSOR_FAULT` and reads `perception_result.qualifiers` via `getattr` / `dict.get` without importing `comlab.core`. `route_case_with_diagnostics` prunes matching rules directly after `_hardware_gate` using `_PRUNE_REASON_FAMILY_GATE` and `_GATING_KEY_VPWR = "control_module_voltage_v:out_of_band"`.
3. **Provenance (PASS):** `_QUALIFIER_RAIL_OUT_OF_BAND` carries `# mirrors comlab/core/perception_contradiction.py:45`. `_vpwr_gate` docstring cites `wiki 08_scoring_to_fusion_rework.md:101` (`T-COMV2-VPWR-GATE-1`) and `02_lab_input_contract.md:142`.
4. **Boundaries (PASS):** Shim import firewall preserved; `isolation.py` remains at pre-existing 4 R0-2 violations.
5. **Tests (PASS):** Three `@pytest.mark.e2e` tests verify gate-on 11.0 V suppression (`not fault_code.startswith("SF-")`), gate-off 11.0 V preservation (`"SF-002"`), and gate-on 13.5 V parity with gate-off. Verified red before fix, green after fix, and red under `_vpwr_gate -> False` mutation.
6. **Structural craft (PASS):** Shallow early-return guard clauses in `_vpwr_gate`, guards against `None`, missing attribute/key, `(str, bytes)`, and non-iterable values without exceptions.
