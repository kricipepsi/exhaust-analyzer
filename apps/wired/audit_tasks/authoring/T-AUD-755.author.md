# T-AUD-755 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-755 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 2;
runs on the agy lane, Neon medium. Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. F-P2-1 on ffdc5aa1: apps/ui/tests 25 files, apps/wired/v7/tests 12 files, both `collected by baseline: False`.
2. apps/wired/pyproject.toml:52 `testpaths = ["tests"]`; v7/tests 61 passed (finding evidence).

### Rulings and the tradeoff that lost ###
- Existing gate, two lines. Lost: a new CI workflow; there is no CI here.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `212 passed` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 3 | RAN | base `138 passed` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits baseline.sh and apps/wired/pyproject.toml testpaths. After T-AUD-743 (apps/*/pyproject.toml).

### Progress hook ###
T-AUD-755: baseline collects apps/ui and wired v7 tests.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
