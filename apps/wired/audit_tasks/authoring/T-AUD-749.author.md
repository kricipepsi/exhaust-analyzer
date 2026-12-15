# T-AUD-749 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-749 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. Probe F-D1-18 on ffdc5aa1: fault_atlas_router.py 1, response.py 1, ingestion.py 41 (18 on lines 342-408).

### Rulings and the tradeoff that lost ###
- Router and response literals ride with slice B (20 items). Lost: a 2-item row of their own.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits COMLab ingestion.py, response.py and fault_atlas_router.py comments and the COMLab wiki. After T-AUD-710 (same file and wiki), T-AUD-696 and T-AUD-745 (router), T-AUD-715 (response.py).

### Progress hook ###
T-AUD-749: COMLab uncited literals 0.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
