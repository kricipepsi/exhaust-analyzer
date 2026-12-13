# T-AUD-718 — authoring sidecar (Windows Cowork, 2026-12-13, batch 2)

Input: ledger row T-AUD-718 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "pre-author additional 20 tasks for overnight loop", second batch). Tier 2;
runs on the agy lane, Neon medium. Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. d2_bdd_trace.py comlab on ffdc5aa1: 19 orphans: 58, 64, 98, 172, 178, 183, 188, 225, 231, 243, 250, 262, 268, 292, 297, 302, 314, 321, 339.

### Rulings and the tradeoff that lost ###
- Two rows of 8 (strict split). Lost: one 16-scenario row past the 40-minute budget.
- Held rows' scenarios excluded. Lost: test them now; their behaviour is about to be ruled.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base ffdc5aa1: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `1093 passed, 5 skipped` on 5e307a5b (2026-12-13); ffdc5aa1 adds only task files |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits COMLab_BDD.md and creates one COMLab test. After T-AUD-696 (comlab tests, v1 retirement); T-AUD-756 runs after it (same BDD file).

### Progress hook ###
T-AUD-718: 8 COMLab BDD orphans tested or retired.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
