# T-AUD-733 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-733 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. P0 at test_fuzz.py:213; :214-215 `except (ValueError, TypeError): pass`.
2. probe_mode06_fuzz.py on the base: fail-open mutant passes 6/6.

### Rulings and the tradeoff that lost ###
- Schema check in the test. Lost: drop the test; fuzzing the sanitizer is the only cover of its edge values.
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
T-AUD-733: fuzz test validates no-exception output; fail-open mutant now fails.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
