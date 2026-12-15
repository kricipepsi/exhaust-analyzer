# T-AUD-826 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-826 (triage S2, T-AUD-672 D12). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-672/D12 on cc2c8a13: `REPRO D12 maf_per_litre(rpm=0)=0.0 LC-003_row_matched=True`.
2. Probe D12 REPRO on cc2c8a13.
3. Baselines on cc2c8a13: registry `728 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- 650 rpm from the OBDLab wiki. Lost: DNA idle_rpm_low -10 % (needs DNA in the helper).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `728 passed, 5 skipped` |
| step 3 | DEFERRED | restore only |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
integration_shim.py. After T-AUD-815; then 827, 828.

### Progress hook ###
T-AUD-826: maf_per_litre None below 650 rpm; D12 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
