# T-AUD-897 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-897 (triage S5, T-AUD-774 D4). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-774/D4 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: comlab `1273 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `1273 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/comlab/analytics/delta_engine.py; labs/comlab/tests/test_t_aud_774_d4.py.

### Progress hook ###
T-AUD-897: The delta engine labels an untrusted pair `SINGLE_POINT`.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
