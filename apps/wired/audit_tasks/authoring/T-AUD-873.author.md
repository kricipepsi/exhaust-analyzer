# T-AUD-873 — authoring sidecar (Windows Cowork, 2026-12-15, overnight)

Input: ledger row T-AUD-873 (triage S4, T-AUD-776 D9). Tier 1, Opus 5.5 medium headless (operator ruling for this session). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-776/D9 on the branch tip after T-AUD-851.
2. Baseline: labs/comlab/registry `744 passed, 5 skipped` at authoring.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row; a raise is an allowed after-state (B83 lesson). R3 allows a defect pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base at authoring |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |
| step 5 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/rules/non_starter.json.

### Progress hook ###
T-AUD-873: Non-starter: NS-001 and NS-002 gate on `rpm lt 400`.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
