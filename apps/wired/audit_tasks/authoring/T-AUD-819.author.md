# T-AUD-819 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-819 (triage S2, T-AUD-671 D1). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-671/D1 on cc2c8a13: `REPRO D1 degradation_mode='FATAL_INCOMPLETE', severity_level='OPTIMAL_HEALTH'`.
2. `SeverityLevel` has three members: CRITICAL_IMMEDIATE_STOP, WARNING_DEGRADED_PERFORMANCE, OPTIMAL_HEALTH.
3. `ui_payload.py::severity_banner` returns `SEVERITY_BANNER[level]` (a KeyError for a new member without R3).
4. Baselines on cc2c8a13: comlab `1150 passed, 5 skipped`; ui `144 passed`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- A new member (rule 8: an unknown outcome is its own state). Lost: WARNING_DEGRADED_PERFORMANCE (claims a fault).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `1150 passed, 5 skipped` |
| step 3 | RAN | base on cc2c8a13: `144 passed` |
| step 4 | RAN | base on cc2c8a13: `282 passed` |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
vocabulary.py, aggregator, ui_payload.py. After T-AUD-818 (ui_payload.py).

### Progress hook ###
T-AUD-819: aborted session -> NOT_ASSESSED; D1 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-15): hand-back B72; R5 adds the response Literal, OBD vocabulary line, drift count and abort pin. `corrections/T-AUD-819_correction_1.md`.
