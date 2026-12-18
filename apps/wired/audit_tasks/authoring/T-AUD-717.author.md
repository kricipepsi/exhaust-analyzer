# T-AUD-717 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-717 (F-D2-12 (T-AUD-685 audit)). Tier 2, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): comlab `1293 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 717: Document and test the vehicle_dna-only reach; lost: give the metadata shape sensor flags (a contract change; see T-AUD-1000).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `1293 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/docs/COMLab_HLD.md, labs/comlab/docs/COMLab_PRD.md; labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py.

### Progress hook ###
T-AUD-717: ERR-CONTRACT-003 has a test, and the HLD/PRD error taxonomy lists it with the request shape that can raise it.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
