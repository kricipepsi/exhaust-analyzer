# T-AUD-714 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-714 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. Probe F-D2-13 on ffdc5aa1: HLD:80, HLD:253 say VALID only; LLD:1298 says VALID+BORDERLINE; code passes three values.
2. Probe F-D2-15: 8 DIFF/NO-CODE lines (EuroEmissionCategory, AirMeteringStrategy, LabRoutingDirectiveReason, FaultFamilyLit, O2SensorType, DegradationMode, ProcessingConfidenceRating).

### Rulings and the tradeoff that lost ###
- Docs follow code. Lost: code follows docs; the validity set was ruled in F-C1-14.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits COMLab PRD, HLD, LLD and Vocabulary docs. After T-AUD-715 (LLD) and T-AUD-696 (ADR); T-AUD-752 runs after it (HLD, LLD).

### Progress hook ###
T-AUD-714: validity set and enum lists match code; F-D2-15 DIFF lines 0.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
