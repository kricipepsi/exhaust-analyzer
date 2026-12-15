# T-AUD-791 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-791 (logic defect T-AUD-671 D6, triage slice S1). Tier 1 code row; Opus 5.5 medium headless
while agy is out (operator 2026-12-14). Code row: Codex second review.

### Verified context ###
1. Probe on base 942c2d5c: `REPRO D6 ... SF-002(0.95) vs CF-001(0.901)`.
2. Edit site: lab_pipeline_aggregator.py select_perception_lambda call.

### Rulings and the tradeoff that lost ###
- Pass gas lambda only when no OBD channel. Lost: change select_perception_lambda itself (it serves other callers and its docstring is right).
- Registers resynced by Cowork after acceptance. Lost: the row resyncs them (serialises parallel rows).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 942c2d5c the probe prints REPRO (the red state) |
| step 2 | DEFERRED | the COMLab suite passes after the edit |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
T-AUD-791 edits lab_pipeline_aggregator.py; T-AUD-792 edits integration_shim.py. Disjoint; they run in parallel.

### Progress hook ###
T-AUD-791: probe T-AUD-671 D6 prints NOREPRO; new tests pass.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
