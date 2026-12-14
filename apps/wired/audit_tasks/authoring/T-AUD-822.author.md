# T-AUD-822 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-822 (triage S2, T-AUD-671 D9). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-671/D9 on cc2c8a13: `REPRO D9 P0310+mil_flashing severity='WARNING_DEGRADED_PERFORMANCE'`.
2. Probe D9 REPRO on cc2c8a13.
3. Baselines on cc2c8a13: comlab `1150 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- Range from tag_discriminator.yaml. Lost: P03xx (over-matches).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `1150 passed, 5 skipped` |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
fault_atlas_router.py. After T-AUD-820.

### Progress hook ###
T-AUD-822: misfire regex covers P0310-P0312; D9 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
