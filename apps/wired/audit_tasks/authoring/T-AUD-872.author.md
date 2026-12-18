# T-AUD-872 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-872 (T-AUD-776 D8). Tier 2, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): registry `774 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 872: 0.9 as a design weight; lost: a research prompt (a confidence cap has no literature value). MAP/rich part split to T-AUD-998.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | suite base `774 passed, 5 skipped` |
| step 2 | DEFERRED | see Verification |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/rules/vacuum_leak.json; labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py.

### Progress hook ###
T-AUD-872: VL-003's `confidence_ceiling` is above its base weight, so VL-003 leads VL-001 when its own full lean evidence holds.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
