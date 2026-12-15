# REVIEW T-AUD-532 — survey: lambda_chem as the full Brettschneider equation (Windows Cowork, 2026-12-11)

**Verdict: ACCEPT, score 3.** Docs row (survey, no code), so no second-model review of the result. The survey is the
plan for T-AUD-549; it gets a Codex plan review there, with the corrections below.

## Facts first
- Commits on `audit-T-AUD-fixes-20261211`: `69e6a01e` (survey), `1eeaddfb` (note, RESULT). `git status --porcelain`
  empty after the run: the R1 run-time patch is reverted.
- gaslab suite after the row: `286 passed, 3 skipped, 4 deselected` (Cowork re-run).
- Re-derived by Cowork with an independent R1 implementation: YAML-PDF_4G_04 (1257, 0.49, 10, 3.5) 1.1325; PDF-4G-04
  (450, 0.05, 13.5, 2.5) 1.1060; TC-021 (150, 3.5, 13.0, 0.4) 0.9158; dead-cat fixture (300, 1.2, 11.8, 1.2) 1.0099
  (+0.0018 NOx term = the survey's 1.0117). All agree with the survey.
- Criteria: 1 (19 test rows + 14 step-4 rows, each classed) met; 2 met (each BOX row names a source and its R1 λ; each
  FIXTURE/CHEMISTRY row shows its derivation); 3 met (R3 arithmetic shown: λ 1.0000 for a dead cylinder at K1 6e-4);
  4 met.

## Findings and rulings carried into T-AUD-549
- **C1 Hcv.** Two corpus sources whose analysers recorded λ match R1 at Hcv 1.7261 to four places (1.1325, 1.106); at
  1.85 they read 1.1280 and 1.1033. One constant: `contracts.Hcv` becomes 1.7261 (Directive 98/69), with a new
  `OCV = 0.0175`. `lambda_chem` uses them when `hcv` is None. Lost: keep 1.85 for "pump petrol" (fact F0635 CONFIRMED
  as a range) beside a second λ-only constant: two H/C values for one fuel.
- **C2 No corpus edits.** The survey proposes `gas_lambda_measured` 0.93 -> 1.00 for era3_003 and EXP-N026. Rejected:
  a recorded measured value is not refitted to a model. Their moves are honest deltas, reported in 549's RESULT.
  Lost: a corpus edit that hides a PASS -> FAIL.
- **C3 Step-4 diff was blind.** `verdict.confidence` is None in all 314 records, so the step missed 7 moved cases
  (Table C). 549's corpus diff compares every dimension outcome and `confidence_score`.
- **C4 BOX #15 accepted:** the wideband-calibrated copy of O2_SENSOR_BIASED_HIGH gets `o2` max 3.5; λ [1.12, 1.18]
  kept; the default box is not changed.
- **C5 OPEN corpus rows** (9) need non-λ routes (SF-005 Mode 06 margin, MF-007, CT-005, MW-007, EF-008 vs SF-001).
  They are FAIL on the base already except CASE-045/CASE-048, whose family PASS rested on a Δλ the old HC weight
  made. Accepted as honest deltas; no row registered here (the routes are the existing v7 accuracy backlog).
- **C6 case_008:** the survey's question (is `gas_lambda_measured` 1.03 an analyser or a sensor figure) stays a
  corpus question, not a 549 item.
