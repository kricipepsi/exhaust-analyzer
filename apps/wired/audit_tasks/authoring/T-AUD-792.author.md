# T-AUD-792 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-792 (logic defect T-AUD-672 D1, triage slice S1). Tier 1 code row; Opus 5.5 medium headless
while agy is out (operator 2026-12-14). Code row: Codex second review.

### Verified context ###
1. Probe on base 942c2d5c: `REPRO D1 fault_code=NF-001 confidence=0.93 is_fault=False`.
2. Edit site: integration_shim.py C9 block.

### Rulings and the tradeoff that lost ###
- Block on confirmed, pending, permanent DTC or MIL. Lost: block only on confirmed DTCs (a pending or permanent code and the MIL also mean the car is not proven healthy).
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
T-AUD-792: probe T-AUD-672 D1 prints NOREPRO; new tests pass.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
