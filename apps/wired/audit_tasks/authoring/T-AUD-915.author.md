# T-AUD-915 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-915 (triage S6, T-AUD-779 D6). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: gaslab `422 passed, 1 skipped, 4 deselected`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | suite base `422 passed, 1 skipped, 4 deselected` |
| step 2 | DEFERRED | see Verification |

### Exclusivity ###
labs/gaslab/gaslab/contracts.py; labs/gaslab/tests/unit/test_t_aud_779_d6.py.

### Progress hook ###
T-AUD-915: GasLab `LambdaBand`, `GasBehavior` and `CatalystStatus` carry the reserved-surface note.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
