# T-AUD-701 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-701 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. P0 at app.py:964 (2026-12-13).
2. Probe on 5e307a5b: 72 of 311 HIGH-score results show Low Certainty (FINDINGS_BASELINE).
3. The probe test f6_confidence_band reads meta, not app.py (test_c5_probes.py:266).

### Rulings and the tradeoff that lost ###
- Score band + separate coverage line. Lost: change COMLab's rating; that rating is a documented data-quality cap (T-COMA-17/21), right for its purpose.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `138 passed` on 5e307a5b (2026-12-13) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits apps/ui/app.py only. Not with any other UI row.

### Progress hook ###
T-AUD-701: label = score band; Data coverage line = processing rating; render probe passes.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
