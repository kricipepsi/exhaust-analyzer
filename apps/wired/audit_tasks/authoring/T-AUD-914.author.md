# T-AUD-914 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-914 (triage S6, T-AUD-779 D5). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: obdlab `665 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | suite base `665 passed` |
| step 2 | DEFERRED | see Verification |

### Exclusivity ###
labs/obdlab/obdlab/schemas/dna_view.py, labs/obdlab/obdlab/schemas/__init__.py; labs/obdlab/tests/unit/test_t_aud_779_d5.py.

### Progress hook ###
T-AUD-914: OBDLab has no orphan `ObdEmissionsView` declaration.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
