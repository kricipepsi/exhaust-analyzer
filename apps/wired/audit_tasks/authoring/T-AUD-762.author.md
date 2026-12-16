# T-AUD-762 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-762 (T-AUD-694 review split). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): dtclab `618 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 762: Dormant tag documented; lost: invent a coolant-evidence source (no input carries one).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `618 passed` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/dtclab/docs/DTC_VOCABULARY.md.

### Progress hook ###
T-AUD-762: DTCLab docs say `CYLINDER_FLUID_MISFIRE` needs coolant evidence that no production caller supplies, so the tag does not fire today.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
