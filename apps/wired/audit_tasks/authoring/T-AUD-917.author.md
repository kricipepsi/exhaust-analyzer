# T-AUD-917 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-917 (T-AUD-780 D1). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): ui `169 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | suite base `169 passed` |
| step 2 | DEFERRED | see Verification |

### Exclusivity ###
apps/ui/app.py, apps/ui/4DLab_UI_FieldMap.md; apps/ui/tests/test_t_aud_917_gas_widget_keys.py.

### Progress hook ###
T-AUD-917: Every key of the UI `GAS_WIDGET_KEYS` names a rendered widget, and FieldMap §6 lists the 5 high-idle fields the UI has.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
