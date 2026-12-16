# T-AUD-906 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-906 (triage S6, T-AUD-777 D5). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: registry `765 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | suite base `765 passed, 5 skipped` |
| step 2 | DEFERRED | see Verification |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/tools/build_corpus.py; labs/comlab/registry/tests/test_t_aud_777_d5.py.

### Progress hook ###
T-AUD-906: `build_corpus.py` drops the unproduced `relabel` disposition.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
