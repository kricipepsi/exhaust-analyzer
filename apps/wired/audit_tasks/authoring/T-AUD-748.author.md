# T-AUD-748 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-748 (F-P5-1 (T-AUD-685 audit)). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): wired `322 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 748: Accepted risk with the existing manifest test as guard; lost: direct references (non-portable) and name reservation (operator-owned).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `322 passed` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
apps/wired/docs/adr/ADR-0001_bare_first_party_dependency_names.md.

### Progress hook ###
T-AUD-748: An ADR records the accepted risk of the bare `fourdapp-*` dependency names and the test that guards it.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
