# T-AUD-691 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-691 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. P0 at state_bucketing.py:76 (code) and :48 (docstring).
2. Probe F-C3-6 reproduces on 5e307a5b: 800 rpm / 80 % -> STABILIZED_IDLE, VE 43.5 FAULT_VE_IDLE_COLLAPSE.

### Rulings and the tradeoff that lost ###
- Load present and out of band -> OFF_TEST_POINT for all rules. Lost: STABILIZED_IDLE only; the same false match hits the high-idle buckets.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `568 passed` on 5e307a5b (2026-12-13) |
| step 3 | RAN | base `212 passed` on 5e307a5b (2026-12-13) |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits OBDLab state_bucketing.py only.

### Progress hook ###
T-AUD-691: load out of band -> OFF_TEST_POINT; RPM-only pass only without load; probe F-C3-6 flips.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
