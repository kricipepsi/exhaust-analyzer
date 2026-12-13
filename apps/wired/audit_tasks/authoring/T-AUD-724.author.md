# T-AUD-724 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-724 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe R0-2 on 5e307a5b: violations 4 (P0).

### Rulings and the tradeoff that lost ###
- Move. Lost: drop the imports; the tests check the whole stack and are worth keeping.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13) |
| step 3 | RAN | base `212 passed` on 5e307a5b (2026-12-13) |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Moves two COMLab test files. Not with T-AUD-739 if it edits the same files (it creates a new one).

### Progress hook ###
T-AUD-724: 2 comlab tests moved to apps/wired/tests; isolation violations 4 -> 0.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
