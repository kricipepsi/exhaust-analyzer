# T-AUD-891 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-891 (T-AUD-674 D15). Tier 3, agy lane gemini-4-neon-high. Plan REQUIRED. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) T-AUD-674/D15 print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): obdlab `667 passed`; comlab `1293 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 891: Plan picks A (named verdict-changing reader) or B (retire, default); lost: ship the field with no reader.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `667 passed` |
| step 3 | RAN | suite base `1293 passed, 5 skipped` |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/obdlab/obdlab/core/sensor_signal_translator.py, labs/obdlab/obdlab/schemas/payload.py, labs/obdlab/obdlab/core/semantic_consistency_checker.py; labs/obdlab/tests/unit/test_t_aud_891_trim_suspect.py.

### Progress hook ###
T-AUD-891: OBDLab's `trim_analytics_suspect` either reaches `OBDLivePayload` with a named reader, or its producer is retired.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
