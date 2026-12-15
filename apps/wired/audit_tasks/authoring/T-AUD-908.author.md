# T-AUD-908 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-908 (triage S6, T-AUD-778 D7). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-778/D7 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: comlab `1288 passed, 5 skipped`; wired `319 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `1288 passed, 5 skipped` |
| step 3 | RAN | suite base `319 passed` |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/comlab/schemas/ingestion.py, apps/wired/wired/composition.py, labs/comlab/tests/unit/test_fault_atlas_router.py, labs/comlab/tests/unit/test_symptom_prior.py, labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py, labs/comlab/tests/fixtures/mock_obd_lab.py; labs/comlab/tests/unit/test_t_aud_778_d7.py.

### Progress hook ###
T-AUD-908: COMLab `OBDLiveDataPayload` has no dead `freeze_frame_pids` mirror, and wired no longer produces it.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
