# T-AUD-913 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-913 (triage S6, T-AUD-779 D4). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-779/D4 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: dtclab `618 passed`; wired `319 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `618 passed` |
| step 3 | RAN | suite base `319 passed` |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/dtclab/dtclab/schemas/dna_view.py, apps/wired/wired/composition.py; apps/wired/tests/test_t_aud_779_d4.py.

### Progress hook ###
T-AUD-913: `DtcLabDnaView.model` is `None` when no model is known, not a fabricated empty string.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
