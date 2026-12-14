# T-AUD-817 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-817 (triage S2, T-AUD-776 D4 (twin D5)). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-776/D4 on cc2c8a13: `REPRO D4 ECT 90 degC rpm 1200 -> OV-001 overheating 0.85`.
2. Probe T-AUD-776/D5 on cc2c8a13: `REPRO D5 ECT 90 degC rpm 850 -> sibling OV-004 0.7 (verdict CF-001)`.
3. OV-001 `ect_c ge 108.0` DEFINITIVE; OV-004 `ect_c gt 110.0` DEFINITIVE; rpm rows SUGGESTIVE.
4. Baselines on cc2c8a13: registry `728 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- GATING keeps the thresholds. Lost: raise the rpm rows (no source).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: REPRO |
| step 3 | RAN | base on cc2c8a13: `728 passed, 5 skipped` |
| step 4 | DEFERRED | restore only |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
overheating.json only.

### Progress hook ###
T-AUD-817: OV-001/OV-004 ECT rows GATING; 776 D4, D5 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-15): hand-back B68; R3 re-pins two OV ECT tier tests; base = count at First action. `corrections/T-AUD-817_correction_1.md`.
