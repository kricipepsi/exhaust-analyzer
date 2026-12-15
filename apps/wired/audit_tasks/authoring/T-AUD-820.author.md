# T-AUD-820 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-820 (triage S2, T-AUD-671 D7). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-671/D7 on cc2c8a13: `REPRO D7 abstained=False sibs=[('MF-001', 0.8), ('EL-001', 0.885)]`.
2. Probe D7 REPRO on cc2c8a13.
3. Baselines on cc2c8a13: comlab `1150 passed, 5 skipped`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- Reported score everywhere a user-visible order or margin is decided.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `1150 passed, 5 skipped` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
fault_atlas_router.py. Router order: 820, 822, 823, 824.

### Progress hook ###
T-AUD-820: margin and siblings on reported scores; D7 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
