# T-AUD-737 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-737 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. P0 at test_cases.py:120; probe on 5e307a5b: 64 early returns of 194.

### Rulings and the tradeoff that lost ###
- Assert the empty contract. Lost: drop the 64 rows; they are the no-fault controls.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `594 passed` on 5e307a5b (2026-12-13) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits one DTCLab test file.

### Progress hook ###
T-AUD-737: no early return; 64 empty rows assert DTCLab's empty result.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
