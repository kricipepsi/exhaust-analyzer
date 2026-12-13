# T-AUD-743 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-743 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe F-P5-5 on 5e307a5b: requires-python '>=3.10', 3 uses of 3.11 stdlib.
2. Probe F-P5-7: comlab only-in-requirements ['pytest', 'pytest-cov']; symptomlab pyyaml spec differs.

### Rulings and the tradeoff that lost ###
- requirements-dev.txt. Lost: delete the tools; the lab venv recipes need them somewhere.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13) |
| step 4 | RAN | base `441 passed, 8 skipped` on 5e307a5b (2026-12-13) |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits lab and app manifests only.

### Progress hook ###
T-AUD-743: requires-python >=3.11 everywhere; test tools to requirements-dev.txt; probes F-P5-5/7.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
