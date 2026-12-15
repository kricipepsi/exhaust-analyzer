# T-AUD-905 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-905 (triage S6, T-AUD-776 D13). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-776/D13 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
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
labs/comlab/registry/rules/sensor_fault.json.

### Progress hook ###
T-AUD-905: The SF-004 description says over-report only; the under-read edge is LC-003's.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
