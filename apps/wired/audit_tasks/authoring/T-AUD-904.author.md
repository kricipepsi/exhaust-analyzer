# T-AUD-904 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-904 (T-AUD-776 D10, D11, D12). Tier 2, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): registry `774 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 904: Remove dead rows in all five rules found by the scan (ledger named three); lost: make the rows reachable (needs multi-state chemistry).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `774 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/rules/mechanical_wear.json, labs/comlab/registry/rules/misfire.json, labs/comlab/registry/rules/rich_mixture.json, labs/comlab/registry/rules/cam_timing.json, labs/comlab/registry/rules/lean_condition.json; labs/comlab/registry/tests/test_t_aud_904_no_dead_chemistry_rows.py.

### Progress hook ###
T-AUD-904: No registry rule has a non-GATING chemistry row whose state differs from its GATING chemistry state.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
