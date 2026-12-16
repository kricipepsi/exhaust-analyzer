# T-AUD-886 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-886 (T-AUD-671 D13). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) T-AUD-671/D13 print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): comlab `1293 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 886: Retire; lost: wire it as a router gate (no reader, Stage C retired by ADR-0012).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `1293 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/comlab/core/lab_pipeline_aggregator.py, labs/comlab/comlab/core/perception_contradiction.py; labs/comlab/tests/unit/test_t_aud_886_no_compensated_rich_store.py.

### Progress hook ###
T-AUD-886: The aggregator no longer computes and stores a `compensated_rich_result` that nothing reads.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
- 2026-12-17 correction 1 (B107, UNSATISFIABLE upheld, Cowork authoring defect): Verification step 1 expected D13 NOREPRO, but D13.py:65 reads lpa.detect_compensated_rich, which R1 removes; step 1 now expects the stale-probe AttributeError; R1 also removes rich_dtc_present and _RICH_DTC_CODES.
