# T-AUD-871 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-871 (triage S4, T-AUD-776 D7). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-776/D7 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: registry `765 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `765 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/rules/sensor_fault.json; labs/comlab/registry/tests/test_t_aud_776_d7.py.

### Progress hook ###
T-AUD-871: Sensor fault: SF-007 (heater, P0053) leads over SF-009 when P0053 is present.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
