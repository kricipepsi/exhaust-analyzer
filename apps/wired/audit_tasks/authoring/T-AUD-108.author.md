# T-AUD-108 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: T-AUD-105 second review F1 (Medium) + F2/F3 (Low), re-derived. Tier 3 (guard logic: rule gating and the
shim's firing predicate). Survey and rehearsal by Cowork; `Plan: NONE` (every value set by rulings R1-R2; the
rehearsal is the plan). Second-model review after the build.

### Verified context ###
1. Scores from the rule data: SF-001/SF-002 base 0.85 + DEFINITIVE o2 row 0.10 = 0.95, no ceiling, no DTC rows;
   SF-003/SF-009 base 0.82, o2 GATING, ceiling 0.90.
2. `_score_rule` sets `any_satisfied` on any satisfied DTC row, including `none_present` (integration_shim.py ~:1055);
   an empty payload scored MW-006 0.70 (and SF-001/SF-002 0.85 once R1 alone was applied: measured).
3. First rehearsal with P0131/P0132/P0134 lost CASE-010 (P0134 at 0.25 V, rich gas, trims +38 %; expected
   sensor_fault -> LC-001): accuracy 224 -> 223. With P0131/P0132 only: changed 0 of 314.
4. Final rehearsal on `fix/T-AUD-107` (`recheck/T-AUD-108/`): new test 7 failed / 5 passed on the base, 12 passed
   after; registry 515/5 -> 527/5, comlab 614, wired 193, ui 79, obdlab 416/2, corpus 0 of 314 (224), ruff clean.

### Rulings and the tradeoff that lost ###
- **R1 exclusion P0131/P0132 on SF-001/SF-002.** Lost: P0134 too (loses CASE-010); weights/ceiling changes.
- **R2 none_present is not positive evidence.** Lost: predicate unchanged (empty payload fires rules).
- T-AUD-105 F2 (weak DTC test body) is covered by `test_o2_circuit_dtc_rows_exact`; the old test stays.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 527 passed 5 skipped; comlab 614 passed |
| step 2 | RAN | wired 193 passed; ui 79 passed; obdlab 416 passed 2 skipped |
| step 3 | RAN | changed 0 of 314; accuracy 224 (before 224) |
| step 4 | RAN | patch saved from the rehearsal diff |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-108: circuit DTC lets SF-003/SF-009 win; none_present is not positive evidence.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)
