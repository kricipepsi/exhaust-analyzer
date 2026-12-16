# T-AUD-930 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-930 (T-AUD-921 residual). Tier 2, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): gaslab `599 passed, 1 skipped, 4 deselected`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | suite base `599 passed, 1 skipped, 4 deselected` |
| step 2 | DEFERRED | see Verification |

### Exclusivity ###
labs/gaslab/gaslab/ranking.py; labs/gaslab/tests/unit/test_t_aud_930_rank_follows_classify.py.

### Progress hook ###
T-AUD-930: GASLab `rank_candidates` orders candidates as `classify` does, so on the T-AUD-673 D3 reading LEAN_MISFIRE is first.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
