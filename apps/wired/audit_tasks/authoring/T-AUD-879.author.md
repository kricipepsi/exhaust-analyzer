# T-AUD-879 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-879 (triage S4, T-AUD-778 D1 (twins D2, D3)). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-778/D1, T-AUD-778/D2, T-AUD-778/D3 print REPRO on the branch tip at authoring (after T-AUD-963).
2. Baselines at authoring: comlab `1269 passed, 5 skipped`; wired `313 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | probe base REPRO |
| step 3 | RAN | probe base REPRO |
| step 4 | RAN | suite base `1269 passed, 5 skipped` |
| step 5 | RAN | suite base `313 passed` |
| step 6 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/comlab/schemas/ingestion.py; labs/comlab/tests/test_t_aud_778_d1.py.

### Progress hook ###
T-AUD-879: Ingestion: the `vehicle_dna` derivation builds the same `SessionMetadata` fields as `composition.py::_build_metadata`.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
