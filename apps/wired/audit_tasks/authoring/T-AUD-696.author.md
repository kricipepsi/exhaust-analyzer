# T-AUD-696 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-696 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. `grep -rn enable_ctxmod` -> fault_atlas_router.py:158, 170, 399, 401, 422 (non-test).
2. Probe F-C1-8 on 5e307a5b: production flags enable_ctxmod False.

### Rulings and the tradeoff that lost ###
- Remove. Lost: wire a setter; no source or rule asks for the load_state modifier, and it would change verdicts with no evidence.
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
Edits fault_atlas_router.py and ADR-0012. Not with T-AUD-745 (COMLab citations).

### Progress hook ###
T-AUD-696: enable_ctxmod and its branches removed; ADR-0012 bullet; grep 0.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
