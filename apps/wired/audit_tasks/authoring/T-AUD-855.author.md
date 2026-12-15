# T-AUD-855 — authoring sidecar (Windows Cowork, 2026-12-15, overnight)

Input: ledger row T-AUD-855 (triage S3, T-AUD-677 D2). Tier 1, Opus 5.5 medium headless (operator ruling for this session). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-677/D2 on the branch tip after T-AUD-851.
2. Baseline: apps/ui `148 passed` at authoring.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row; a raise is an allowed after-state (B83 lesson). R3 allows a defect pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base at authoring |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
apps/ui/ui_payload.py.

### Progress hook ###
T-AUD-855: UI payload emits the C9 counters as `int`.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
