# T-AUD-746 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-746 (F-C3-15 (T-AUD-685 audit)). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): obdlab `667 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 746: Document as defensive (LLD wording); lost: make it reachable (the gates raise by design) or delete the enum (8 readers).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `667 passed` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/obdlab/docs/HLD_OBDLab.md, labs/obdlab/docs/PRD_OBDLab.md, labs/obdlab/docs/DLD_OBDLab.md, labs/obdlab/docs/OBD_VOCABULARY.md, labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md.

### Progress hook ###
T-AUD-746: No OBDLab or vocabulary doc lists `SEMANTIC_ERROR` as a normal gate outcome; each says it is a defensive path.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
