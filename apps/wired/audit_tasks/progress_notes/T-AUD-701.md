# T-AUD-701 — UI Confidence Label (`apps/ui/app.py`)

## First action baseline (UTC `2026-12-13T22:14:38Z`)
- Branch: `agy/T-AUD-701` (worktree of `C:/4DApp/repo`, expected per lane rules)
- `BASE`: `e03bc7b6`
- `git status --porcelain`: clean (no lines)
- P0 anchor: `apps/ui/app.py:964`: `band_label = str(meta.processing_confidence_rating).replace("_", " ").title()`
- Preconditions: `checked` (`apps/ui/app.py`, `audit/scratch/C5/test_c5_probes.py` present)
- P1 wiki check: `labs/comlab/wiki/09_calibration_confidence.md` lines 51-61 (`## Confidence tiers redefined {#CONCEPT_CONF_TIER}`): `HIGH_ASSURANCE` >= 0.80, `DEGRADED_ASSURANCE` 0.50-0.80, `LOW_CERTAINTY` < 0.50.
- Baseline Step 1 (`audit/scratch/C5/test_c5_probes.py -k test_f6_render_low_certainty_score_one`):
  ```
  .                                                                        [100%]
  1 passed, 18 deselected in 2.36s
  ```
  Note (soft `STATE-MISMATCH`, recorded in `T-AUD-701.blocker.json` with `stopped: false`, validated `OK`): `era1_001` currently produces `processing_confidence_rating='HIGH_ASSURANCE'`, `confidence_score=1.0`, `abstained=False`, so Step 1 already passes on base `e03bc7b6`. Meanwhile `test_f6_confidence_band_vs_score` fails on 72/311 corpus cases (`('Low Certainty', 'HIGH', False) x34 e.g. era1_008:CF-001:1.00; ('Low Certainty', 'HIGH', True) x38 e.g. era1_011:MF-001:1.00`), confirming the UI bug in `apps/ui/app.py:964` is live.
- Baseline Step 2 (`apps/ui` pytest): `138 passed in 11.36s`

## Readiness challenge
- **(a) Starting state matches task:** P0 (`apps/ui/app.py:964`), P1 (`labs/comlab/wiki/09_calibration_confidence.md` §CONCEPT_CONF_TIER), preconditions, and Step 2 base (`138 passed`) match. Step 1 (`test_f6_render_low_certainty_score_one` on `era1_001`) already passes on base `e03bc7b6` (soft `STATE-MISMATCH` logged in `T-AUD-701.blocker.json`, `stopped: false`); the UI defect at `apps/ui/app.py:964` is still live.
- **(b) Test fails for intended reason:** NEW `apps/ui/tests/test_t_aud_701_confidence_label.py` (6 tests) failed 6/6 on base `e03bc7b6` before editing `apps/ui/app.py` (red-gate assertion lines recorded below).
- **(c) Independently derived decisive expected value compared with test:** By `labs/comlab/wiki/09_calibration_confidence.md` §CONCEPT_CONF_TIER and R1/R2: score `1.00` (`abstained=False`, `processing_confidence_rating="LOW_CERTAINTY"`) -> `**Confidence Rating:** \`High Assurance\` (Score: \`1.00\`)` and `**Data coverage:** \`Low Certainty\``; score `0.90` (`abstained=True`, `processing_confidence_rating="HIGH_ASSURANCE"`) -> `**Confidence Rating:** \`Low Certainty\` (Score: \`0.90\`)` and `**Data coverage:** \`High Assurance\``; boundary edges `0.80` -> `High Assurance`, `0.50` -> `Degraded Assurance`, `0.49` -> `Low Certainty`.
- **(d) No contradiction or missing decision prevents implementation:** R1 and R2 are unambiguous; `apps/ui/app.py` is the only production file in `### Files to touch ###`.
- **(e) Teach-back:** `apps/ui/app.py` derives the `**Confidence Rating:**` band label from `verdict.confidence_score` (and forces `Low Certainty` when `verdict.abstained` is true) using wiki 09 thresholds, and renders `meta.processing_confidence_rating` title-cased on a separate `**Data coverage:**` line underneath. The decisive check is that NEW `AppTest` tests in `apps/ui/tests/test_t_aud_701_confidence_label.py` fail on base `e03bc7b6` and pass after the edit, while Step 1 (`test_f6_render_low_certainty_score_one`) and Step 2 (`apps/ui` pytest) pass.

## Design & Boundary Cases
- Helper in `apps/ui/app.py` (chosen over `ui_payload.py` because `ui_payload.py` is outside `### Files to touch ###`):
  - Signature: `def _confidence_band_label(score: float, abstained: bool) -> str:`
  - Raises: none (pure comparison on `float` and `bool` from Pydantic-validated `DiagnosticVerdict`).
  - Boundary cases: `abstained=True` with any score (`0.90`, `1.00`, `0.00`) -> `"Low Certainty"`; `abstained=False`: `1.00` -> `"High Assurance"`, `0.80` -> `"High Assurance"`, `0.79` -> `"Degraded Assurance"`, `0.50` -> `"Degraded Assurance"`, `0.49` -> `"Low Certainty"`, `0.00` -> `"Low Certainty"`.
- Rejected approach: placing the helper in `apps/ui/ui_payload.py` (out of write scope).

## Assumptions worked past
- `**Data coverage:**` is rendered with `st.markdown(f"**Data coverage:** \`{coverage_label}\`")` directly below `st.markdown(f"**Confidence Rating:** \`{band_label}\` (Score: \`{score_val:.2f}\`)")` to match the exact markdown formatting of the Confidence Rating line.
- Because `test_f6_render_low_certainty_score_one` already passes on base `e03bc7b6` (`era1_001` yields `HIGH_ASSURANCE`), the red-gate proof rests on NEW `apps/ui/tests/test_t_aud_701_confidence_label.py` (and `T-AUD-701.blocker.json` records the soft `STATE-MISMATCH`).

## Red gate on base `e03bc7b6` (R4)
Command: `cd apps/ui; PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider --tb=short tests/test_t_aud_701_confidence_label.py`
Result: `6 failed in 2.65s`
- `test_p2_score_one_with_low_certainty_rating_shows_high_assurance_and_data_coverage` (`tests/test_t_aud_701_confidence_label.py:67`):
  `assert lines[conf_idx] == "**Confidence Rating:** \`High Assurance\` (Score: \`1.00\`)"` -> got `**Confidence Rating:** \`Low Certainty\` (Score: \`1.00\`)`
- `test_abstained_high_score_shows_low_certainty` (`tests/test_t_aud_701_confidence_label.py:82`):
  `assert lines[conf_idx] == "**Confidence Rating:** \`Low Certainty\` (Score: \`0.90\`)"` -> got `**Confidence Rating:** \`High Assurance\` (Score: \`0.90\`)`
- `test_score_band_thresholds[0.8-LOW_CERTAINTY-High Assurance-Low Certainty]` (`tests/test_t_aud_701_confidence_label.py:104`):
  `assert lines[conf_idx] == "**Confidence Rating:** \`High Assurance\` (Score: \`0.80\`)"` -> got `Low Certainty`
- `test_score_band_thresholds[0.79-HIGH_ASSURANCE-Degraded Assurance-High Assurance]` (`tests/test_t_aud_701_confidence_label.py:104`):
  `assert lines[conf_idx] == "**Confidence Rating:** \`Degraded Assurance\` (Score: \`0.79\`)"` -> got `High Assurance`
- `test_score_band_thresholds[0.5-DEGRADED_ASSURANCE-Degraded Assurance-Degraded Assurance]` (`tests/test_t_aud_701_confidence_label.py:105`):
  `assert lines[conf_idx + 1] == "**Data coverage:** \`Degraded Assurance\`"` -> got `<div class="dx-card dx-card-top1">...` (no Data coverage line)
- `test_score_band_thresholds[0.49-HIGH_ASSURANCE-Low Certainty-High Assurance]` (`tests/test_t_aud_701_confidence_label.py:104`):
  `assert lines[conf_idx] == "**Confidence Rating:** \`Low Certainty\` (Score: \`0.49\`)"` -> got `High Assurance`

## VERIFICATION GATE
- Verdict: `CLEAN` (all in-scope gates pass; soft `STATE-MISMATCH` on Step 1 base recorded in `T-AUD-701.blocker.json` with `stopped: false`).
- `py_compile`: `apps/ui/app.py`, `apps/ui/tests/test_t_aud_701_confidence_label.py` — exit 0.
- `ruff check`: `All checks passed!` (exit 0).
- `ruff check --select S`: 0 findings on edited lines (only pre-existing `S110` at untouched `apps/ui/app.py:153` and standard pytest `S101` asserts in test file).
- `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` on both files.
- Verification Step 1 (`audit/scratch/C5/test_c5_probes.py -k test_f6_render_low_certainty_score_one`): `1 passed, 18 deselected in 2.27s`.
- Verification Step 2 (`apps/ui` pytest suite): `144 passed in 13.07s` (base `138 passed` + 6 NEW tests).
- Verification Step 3 (`git status --porcelain` & `git diff HEAD --stat`): only the authorized paths of `### Files to touch ###` plus `T-AUD-701.blocker.json`.

## CODE REVIEW
- **Scope (PASS):** Diff in `apps/ui/app.py` is +17/-4 lines, adding `_confidence_band_label(score, abstained)` and the `**Data coverage:**` markdown line. Zero unrelated refactors.
- **Contracts (PASS):** No COMLab schema or lab payload changes; UI reads existing `verdict.confidence_score`, `verdict.abstained`, and `meta.processing_confidence_rating`.
- **Provenance (PASS):** Both threshold literals (`0.80` and `0.50`) carry `# wiki: §09_calibration_confidence CONCEPT_CONF_TIER`.
- **Boundaries (PASS):** No cross-lab imports added; `_confidence_band_label` is called directly at `apps/ui/app.py:976` (not orphaned).
- **Tests (PASS):** 6 NEW `AppTest` tests in `apps/ui/tests/test_t_aud_701_confidence_label.py`, all 6 red-gated on base `e03bc7b6` and green after the edit; no network calls; no probes edited.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-13T22:14:38Z` | `2026-12-13T22:18:23Z` | `3.8` | `ABSENT` |
