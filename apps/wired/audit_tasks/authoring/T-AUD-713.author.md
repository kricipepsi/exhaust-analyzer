# T-AUD-713 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-713 (F-D2-14 (T-AUD-685 audit)). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): .

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 713: Fix the copy, keep the mode; lost: a new mode for non-starters (renames a contract value used by 5 tests and 3 docs).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | DEFERRED | see Verification |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/docs/COMLab_PRD.md.

### Progress hook ###
T-AUD-713: The COMLab PRD `GAS_DOMINANT` chip copy is true for a non-starter, whose gas inputs are skipped.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
