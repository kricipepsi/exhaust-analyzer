# T-AUD-248 — authoring sidecar (Windows Cowork, 2026-12-08, overnight loop)

Input: Cowork ruling on T-AUD-239 (the VPWR gate must reach routing; lost: amend the wiki). Surveys:
`C:/4DApp/recheck/overnight/survey239.md`, `C:/4DApp/recheck/scratch/survey_T-AUD-248.md`.

### Verified context ###
1. **P4** probe (survey239 item 5): 11 V gate off `SF-002 O2_SENSOR_BIASED_LOW`; gate on `SF-002 None`.
2. **P1** MEASURED on fix/T-AUD-239 (e9398199): COMLab `tests` 373 passed; registry tests 585 passed, 5 skipped,
   4 deselected.
3. Gate pattern: `route_case_with_diagnostics` prunes with `_non_starter_gate` and `_hardware_gate`
   (integration_shim.py:1441-1461); prune constants at :169-181; `perception_result` read at :433-441.
4. The qualifier is added at perception_contradiction.py:206 only under `enable_vpwr_gate` and a rail below 12.0 or
   above 15.0 V; no routing code reads it (survey_T-AUD-248 item 3). Nine SF rules, family `sensor_fault`
   (schema_v2.py:90).

### Rulings and the tradeoff that lost ###
- Reuse `family_gate` with a new gating key. Lost: a new prune reason (two consumers would need it).
- Prune the whole sensor_fault family (the wiki says "suppress sensor-fault routing"). Lost: only SF-001/SF-002 (the
  O2-bias rules); the wiki names the family, and a corrupt rail corrupts every sensor reference.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 2 | RAN | P1 before (fact 2) |
| step 1 | DEFERRED | the tests are new; the plan measures the three baseline codes |
| step 3 | DEFERRED | ruff on two files |

### Exclusivity ###
Runs alone on `fix/T-AUD-248`.

### Progress hook ###
T-AUD-248: VPWR gate reaches v2 routing (sensor_fault family pruned on RAIL_OUT_OF_BAND); 3 e2e tests.

### Cold read ###
cold read 2026-12-08: skipped, plan-gated (Plan REQUIRED; reviewed at the plan gate).

### Correction history ###
- correction 1 (2026-12-08, at the plan gate, carried in the lane go prompt): P2 3 passed -> 5 passed; pytest -k matches the module name test_real_routing, so the 2 existing vpwr tests are selected (Cowork spec defect, verified with --collect-only). Codex plan review added C2 (step 2 first) and C3 (mutation by node id); all applied.
