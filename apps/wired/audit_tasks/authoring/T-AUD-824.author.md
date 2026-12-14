# T-AUD-824 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-824 (triage S2, T-AUD-671 D11). Tier 3: agy lane, Neon high. Plan REQUIRED.
Code row: second review by lane Opus 5.5 medium (Codex while the Opus quota is out, ruling 2026-12-14).

### Verified context ###
1. Probe T-AUD-671/D11 on cc2c8a13: `REPRO D11 kinetic_power_loss_pct=0.0 vs PowerLossAnalytics.estimate_kinetic_loss=19.4`.
2. `fault_atlas_router.py`: `self._analytics = analytics  # lld: §6.4`; no call to `self._analytics.compute`.
3. `PowerLossAnalytics.compute(self, request, cylinder_count, downstream_o2_present=False, has_catalyst=True, lambda_perception_delta=0.0, o2_sensor_bias_verdict=None)`.
4. Baselines on cc2c8a13: comlab `1150 passed, 5 skipped`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- Plan REQUIRED, tier 3 (a new call path).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `1150 passed, 5 skipped` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
fault_atlas_router.py. After T-AUD-823; last of the router chain.

### Progress hook ###
T-AUD-824: Stage D wired into route(); D11 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
