# T-AUD-843 — authoring sidecar (Windows Cowork, 2026-12-15, overnight)

Input: ledger row T-AUD-843 (triage S3, T-AUD-674 D10). Tier 1, Opus 5.5 medium headless (operator ruling for this session). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-674/D10, T-AUD-674/D11 print REPRO on the branch tip after T-AUD-834.
2. Baselines: obdlab `590 passed`; wired `284 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 lets a pin of the defect itself be re-pinned in its own commit (tonight's B77 pattern). Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO (Cowork, overnight) |
| step 2 | RAN | probe base REPRO (Cowork, overnight) |
| step 3 | RAN | `590 passed` at authoring |
| step 4 | RAN | `284 passed` at authoring |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
labs/obdlab/obdlab/core/pid_ingestion_validator.py. After T-AUD-842.

### Progress hook ###
T-AUD-843: PIDIngestionValidator rejects non-integral values for integer-typed inputs.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
