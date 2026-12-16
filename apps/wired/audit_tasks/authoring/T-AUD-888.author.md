# T-AUD-888 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-888 (triage S5, T-AUD-671 D15). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-671/D15 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: comlab `1273 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `1273 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/comlab/core/fault_atlas_router.py; labs/comlab/tests/test_t_aud_671_d15.py.

### Progress hook ###
T-AUD-888: The symptom-prior boost applies the `load_state` context modifier under its cap.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
