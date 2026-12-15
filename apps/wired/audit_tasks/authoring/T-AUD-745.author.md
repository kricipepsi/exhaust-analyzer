# T-AUD-745 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-745 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe F-D1-11 on 5e307a5b: 29 UNRESOLVED_FILE rows over 7 files; only OilburnCases.md exists (planning/).

### Rulings and the tradeoff that lost ###
- Mark as no source. Lost: write the missing wiki pages; that is content work with no source yet.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13) |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Comment edits across COMLab. Runs after T-AUD-696, 715, 716 and 744 (same package).

### Progress hook ###
T-AUD-745: 29 COMLab citations repointed or marked no source; probe F-D1-11.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
