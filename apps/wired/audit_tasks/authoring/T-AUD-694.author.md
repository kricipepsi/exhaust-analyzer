# T-AUD-694 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-694 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. P0 at vocabulary.py:109.
2. Probe F-C3-13 on 5e307a5b: ['MISFIRE_HISTORY', 'CYLINDER_FLUID_MISFIRE'] with no coolant data.
3. Probe F-C3-17: 'P0171\n' -> LEAN_HISTORY.

### Rulings and the tradeoff that lost ###
- fullmatch. Lost: strip input; a stripped code hides a malformed upstream value.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `594 passed` on 5e307a5b (2026-12-13) |
| step 4 | RAN | base `212 passed` on 5e307a5b (2026-12-13) |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits DTCLab freeze_frame_extractor.py and vocabulary.py. Not with T-AUD-693 (ranking.py imports vocabulary) or T-AUD-708.

### Progress hook ###
T-AUD-694: CYLINDER_FLUID_MISFIRE needs coolant evidence; DTC regex fullmatch; probes F-C3-13/17 flip.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
