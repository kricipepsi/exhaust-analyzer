# T-AUD-747 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-747 (F-C3-3 (T-AUD-685 audit)). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): .

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 747: Document as corpus-only; lost: new UI fields (a mechanic has no drive-cycle count or DFCO flag to type in).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | DEFERRED | see Verification |

### Exclusivity ###
labs/obdlab/docs/HLD_OBDLab.md.

### Progress hook ###
T-AUD-747: The OBDLab HLD says which of gates 5-7 get a value on a UI request and which are corpus-only.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
