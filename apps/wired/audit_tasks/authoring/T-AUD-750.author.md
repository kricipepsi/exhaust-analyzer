# T-AUD-750 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-750 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 1;
runs on the agy lane, Neon medium. Docs row: no second review.

### Verified context ###
1. Probe F-D1-18 on ffdc5aa1: contracts.py 11, process.py 4, rule_engine.py 1.

### Rulings and the tradeoff that lost ###
- GASLab and VINLab in separate rows (16 each). Lost: one 32-item row (over the slice).
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `314 passed, 1 skipped, 4 deselected` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits GASLab contracts.py, process.py and rule_engine.py comments and the GASLab wiki. After T-AUD-721 (GASLab docs and wiki) and T-AUD-740.

### Progress hook ###
T-AUD-750: GASLab uncited literals 0.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
