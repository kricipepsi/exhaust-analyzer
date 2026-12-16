# T-AUD-736 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-736 (F-P4-7 (T-AUD-685 audit)). Tier 2, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): registry `774 passed, 5 skipped`; comlab `1293 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | RAN | suite base `774 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | RAN | suite base `1293 passed, 5 skipped` |
| step 5 | DEFERRED | see Verification |

### Exclusivity ###
(tests only); labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py.

### Progress hook ###
T-AUD-736: Every reachable C-branch body of the registry `_score_rule` override cascade is executed by a registry test.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
- 2026-12-17 correction 1 (B109, UNSATISFIABLE upheld, Cowork authoring defect): F-P4-7 run with positional `tests` overrides pyproject testpaths and never collects registry/tests; R1 and step 1 now pass `tests registry/tests`.
