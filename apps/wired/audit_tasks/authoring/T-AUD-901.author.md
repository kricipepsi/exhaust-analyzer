# T-AUD-901 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-901 (triage S6, T-AUD-774 D10). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: comlab `1273 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `1273 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/comlab/observability/_tracer.py.

### Progress hook ###
T-AUD-901: The tracer docstring says which failures fall back to no-op, and that a missing collector is not detected at init.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
