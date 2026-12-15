# T-AUD-851 — authoring sidecar (Windows Cowork, 2026-12-15, overnight)

Input: ledger row T-AUD-851 (triage S3, T-AUD-675 D5). Tier 1, Opus 5.5 medium headless (operator ruling for this session). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-675/D5 print REPRO on the branch tip after T-AUD-834.
2. Baselines: dtclab `599 passed`; wired `284 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 lets a pin of the defect itself be re-pinned in its own commit (tonight's B77 pattern). Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO (Cowork, overnight) |
| step 2 | RAN | `599 passed` at authoring |
| step 3 | RAN | `284 passed` at authoring |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
labs/dtclab/dtclab/core/mode06_evaluator.py.

### Progress hook ###
T-AUD-851: Mode $06 rejects a non-finite margin.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
- 01 (2026-12-15): hand-back B83; R1a rejects a non-finite margin with ValueError; probe after-state is the traceback. `corrections/T-AUD-851_correction_1.md`.
