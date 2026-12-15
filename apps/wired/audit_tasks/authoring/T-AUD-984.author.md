# T-AUD-984 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-984 (triage S5, T-AUD-672 D13 (remainder after T-AUD-889)). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-672/D13 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: registry `771 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `771 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/integration_shim.py, labs/comlab/registry/tests/test_integration_shim.py, labs/comlab/registry/tests/test_t_aud_672_d13.py; labs/comlab/registry/tests/test_t_aud_984_dispatch_aliases.py.

### Progress hook ###
T-AUD-984: The v2 shim `_PID_DISPATCH` has no key that no rule and no shim reader reads.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
