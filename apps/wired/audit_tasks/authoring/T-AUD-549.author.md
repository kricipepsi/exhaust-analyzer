# T-AUD-549 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: the accepted T-AUD-532 survey and `reviews/REVIEW_T-AUD-532.md` (C1-C6). Tier 3, Opus 5.5 medium headless.
Plan: the survey, reviewed by Codex (`C:/4DApp/recheck/codex/T-AUD-549_plan_review.md`, PROCEED AFTER CORRECTIONS).

### Verified context ###
1. `contracts.py` holds P0 and P1 (`grep -n '^HC_FACTOR\|^Hcv'`, base 8d4f8fca).
2. gaslab at 8d4f8fca: `286 passed, 3 skipped, 4 deselected` (Cowork, after T-AUD-532).
3. Cowork re-derived R1 at Hcv 1.7261: (1257, 0.49, 10, 3.5) 1.1325; (450, 0.05, 13.5, 2.5) 1.1060; at Hcv 1.85 1.1280
   and 1.1033 (one-off python, 2026-12-11).
4. `Hcv` readers: `contracts.py`, `__init__.py`, `test_contracts.py::test_hcv_constant`, `test_brettschneider.py::test_custom_hcv`
   (`grep -rn '\bHcv\b' --include=*.py labs apps`); `apps/ui/_sample_app_reference.py` only names it in help text.
5. `_calibrate_o2_bias_high_bounds` sets only `lambda` in the wideband copy (rule_engine.py, `def _calibrate_o2_bias_high_bounds`).

### Rulings and the tradeoff that lost ###
- Codex finding 1 adopted (CO2 = 0 form). Lost: water term 0 at CO2 0 (wrong when CO > 0).
- C1-C6 per REVIEW_T-AUD-532.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | R1 alone: P3 (survey); the survey's Table A resolutions were run through classify (checked rows) |
| step 2 | RAN | `1057 passed, 5 skipped` at 205fb9f9 (T-AUD-510); no comlab file changed since |
| step 3 | DEFERRED | `passed`, no `failed` |
| step 4 | RAN | counts block (survey R4) |
| step 5 | DEFERRED | moved-case lines then `compared 314` |
| step 6 | RAN | four `CLAIMS OK` (T-AUD-537 close, vinlab; gaslab group at 8d4f8fca) |
| step 7 | RAN | `OK facts` at 8d4f8fca |
| step 8 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits gaslab code, tests, the gaslab-code register and the facts files. No other gaslab row and no facts rebuild may
run while it runs (541, 550 wait).

### Progress hook ###
T-AUD-549: lambda_chem = Directive 98/69 Brettschneider (K1 6e-4, Hcv 1.7261, Ocv 0.0175); 19 fixtures; corpus diff.

### Cold read ###
skipped, plan-gated: the survey is the plan, reviewed by Codex.

### Correction history ###
- 2026-12-11: B37 upheld (the survey missed the euro_2 test that reuses `_CAM_MAP_IDLE`). Correction 2 sets its 2500
  reading to (1150, 3.0, 11.0, 0.0, 300), R1 λ 0.8614. Lost: the old idle inline (λ 0.8993, outside the fallback window).
