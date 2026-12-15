# T-AUD-690 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-690 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. `grep -c 'iat or 25.0' ve_engine.py` -> 5 (P0).
2. P1 at payload.py:81; P2 at sensor_signal_translator.py:138.
3. Bucket tuple holds STRESS_IDLE and REGULATORY_HIGH_IDLE (ve_engine.py:258-259 per F-D1-3 recheck).
4. Probes reproduce on 5e307a5b.

### Rulings and the tradeoff that lost ###
- Unknown, not an error, for bad VE. Lost: raise PIDValidationError; that aborts OBDLab for one derived figure.
- STRESS_IDLE only (wiki). Lost: keep the code; the wiki is the cited source and no other source names REGULATORY_HIGH_IDLE.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | 2026-12-13 on 5e307a5b: `sed -i 's/iat or 25\.0/(25.0 if iat is None else iat)/g' ve_engine.py`, then step 1 -> `F-C3-5: report probe PASSED (defect not reproduced)`; file restored with `git checkout --` |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 4 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 5 | RAN | base `568 passed` on 5e307a5b (2026-12-13) |
| step 6 | RAN | base `212 passed` on 5e307a5b (2026-12-13) |
| step 7 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits OBDLab ve_engine.py (and maybe sensor_signal_translator.py). T-AUD-706 runs after it.

### Progress hook ###
T-AUD-690: IAT 0 kept; zero air / VE>200 -> UNKNOWN; MAF contamination STRESS_IDLE only; 4 probes flip.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 2026-12-13 (Cowork, hand-back 2x SCOPE hard): test_ve_engine.py and pid_logset/logset.json (case 18) pin the old REGULATORY_HIGH_IDLE behaviour R5 says to update in place, but were missing from Files to touch. Added both; case 18 moves into STRESS_IDLE. Ruling: CONFIRMED, authoring defect (same generator gap as T-AUD-689).
