# T-AUD-437 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-433 probe, CONTRADICTED anchor CK0365 (`wikiaudit/RULINGS.csv` row T-AUD-433). Tier 2 code row: no
survey, `Plan: NONE`; review re-runs the Verification and a second model reviews the result. Runs on the Hydrogen
lane (agyloop PID 11300 running since 2026-12-10 13:48; CLAUDE.md tier 2 -> `gemini-4-hydrogen-medium`).

### Verified context ###
1. P1 (2026-12-10, `audit-T-GASA-59`): `grep -n '"value": 0.1,' .../catalyst_failure.json` -> 1 line (283), the
   CF-006 obd_lambda row; `source_wiki_refs` printed by RuleSet load: GAS_VOCABULARY §3, OBD_VOCABULARY §3,
   DTC_VOCABULARY §4.
2. T-AUD-433 probe: pydantic rejects `normalized_obd_lambda` 0.0 and 0.1 (`greater_than_equal`), accepts 0.7.
3. Baselines (2026-12-10, `audit-T-GASA-59` at 69c7c3e2): registry `650 passed, 5 skipped in 3.61s`; COMLab
   `403 passed in 9.20s`; the registry run rewrites `registry/docs/case_library.html` (restored with git checkout).
4. Simulation of R4 on the unmodified tree (`$PY -c` from labs/comlab, RuleSet + `_check_obd_evidence`): CF-006
   obd_lambda rows 1; a row satisfied at delta 0.10 False, -0.10 False, 0.05 False. So 3 NEW fail, 1 PIN passes (R5).
5. `test_catalyst_failure_rules.py::test_obd_lambda_perception` loads only `catalyst_failure.json` and asserts some
   rule has pid `obd_lambda`; CF-006 is the only one, so R1 without R3 fails it.
6. `lambda_perception_delta` already drives ecu_fault and sensor_fault rows (operators gt/lt, values +/-0.05).
7. OBD_VOCABULARY §12.5 line "If `|obd_lambda − gas_lab_lambda| ≥ 0.08` → surface `perception_contradiction`"
   (grep count 1).

### Rulings and the tradeoff that lost ###
- **Perception delta +/-0.08** (OBD_VOCABULARY §12.5, a catalyst masking signal). Lost: an `obd_lambda ge 1.3` "pinned
  lean" sentinel (a dead narrowband maps to 1.05, not 1.3, so it would not fire either), and the +/-0.05 of the sensor
  rules (the vocabulary names 0.08 for the catalyst cross-check).
- **Two one-sided rows**, not a new `abs_ge` operator: the operator set is closed (`schema_v2` Literal) and additive
  scoring makes two rows equal to one absolute test.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | before: `650 passed, 5 skipped` (after: +4 -> 654) |
| step 1 (R4 +4) | SIMULATED | Verified context 4: 3 NEW fail, 1 PIN passes on the unmodified rule |
| step 2 | RAN | `403 passed` |
| step 3 | DEFERRED | ruff on the two test files; asserts `All checks passed!` |
| step 4 | RAN | `git checkout -- .../case_library.html` restored the re-render; status empty after |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-437: CF-006 perception evidence can fire (delta +/-0.08 instead of unreachable obd_lambda <= 0.1).

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
