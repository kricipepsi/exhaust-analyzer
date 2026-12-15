# T-AUD-739 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-739 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe F-P4-2 on 5e307a5b: only a TypeError in test_tunable_reweight notices the mutant.
2. Probe F-P4-6: failing only under the mutant 0.

### Rulings and the tradeoff that lost ###
- Tests at the guard. Lost: rely on downstream caps; they hide the lift-site defect.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13) |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Creates one COMLab test file. If T-AUD-696 ran first, rebase nothing: the guards are untouched by it.

### Progress hook ###
T-AUD-739: 2 NEW router tests catch the F-P4-2 and F-P4-6 mutants.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
