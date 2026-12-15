# T-AUD-823 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-823 (triage S2, T-AUD-671 D10). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-671/D10 on cc2c8a13: `REPRO D10 de_cat=True+mil_flashing+P0301 severity='CRITICAL_IMMEDIATE_STOP'`.
2. Probe D10 REPRO on cc2c8a13.
3. Baselines on cc2c8a13: comlab `1150 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- Guard at the function. Lost: guard at each caller (two places).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `1150 passed, 5 skipped` |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
fault_atlas_router.py. After T-AUD-822.

### Progress hook ###
T-AUD-823: catalyst override gated on has_catalyst; D10 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
