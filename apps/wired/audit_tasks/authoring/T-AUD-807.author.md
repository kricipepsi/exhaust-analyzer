# T-AUD-807 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-807 (triage S1). Runs on the agy lane, Neon medium. Code row: second review by Codex.

### Verified context ###
1. process.py `process` passes `context.reading_high` to `classify` unchecked and copies it into the six `high_idle_*` fields.
2. After T-AUD-806 (merged) the D5 probe prints `NOREPRO D5`: its pure-air high reading now has λ = inf, clamped 2.5, which fails the
   WORN_VALVE_SEALS λ window. Triage S1 predicted this; the row's pass line is therefore the NEW test, not the probe.
3. Measured on 7c001745 with the probe's DNA and idle reading (hc 350, co 0.2, co2 14.5, o2 0.2): high (8, 0.01, 4.5, 0.05, 5):
   λ 1.006, sample_validity INVALID, process -> WORN_VALVE_SEALS (the defect). High (20, 0.1, 14.8, 0.1, 30): VALID -> WORN_VALVE_SEALS.
4. Baselines on 7c001745: gaslab `334 passed, 1 skipped, 4 deselected`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- Drop the invalid high reading; keep the valid idle analysis. Lost: SAMPLE_INVALID for the whole session (throws away a valid idle sample).
- high_idle_* report None when dropped. Lost: report the invalid values (the 672 D7 defect class: invalid gas reaching rules).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | the NEW test file does not exist on the base; its after-state is the criterion |
| step 2 | RAN | gaslab on 7c001745: 334 passed, 1 skipped, 4 deselected |
| step 3 | RAN | wired on 7c001745: 282 passed |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits process.py only. T-AUD-808..810 (resolution.py) are separate rows; no parallel row now.

### Progress hook ###
T-AUD-807: invalid high-idle reading dropped before classify; NEW test 2 passed.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-14): B63 upheld; R4(a) no longer asserts "not WORN_VALVE_SEALS" (the idle reading alone gives it); NEW case (c) co2 5.0 -> VVT_FAILURE without R1. See corrections/T-AUD-807_correction_1.md.
