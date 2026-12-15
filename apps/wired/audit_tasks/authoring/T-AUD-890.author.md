# T-AUD-890 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-890 (triage S5, T-AUD-673 D17). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-673/D17 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: gaslab `419 passed, 1 skipped, 4 deselected`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `419 passed, 1 skipped, 4 deselected` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/gaslab/gaslab/rule_engine.py; labs/gaslab/tests/test_t_aud_673_d17.py.

### Progress hook ###
T-AUD-890: The GASLab CoC λ window never inverts.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
