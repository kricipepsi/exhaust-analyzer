# T-AUD-808 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-808 (triage S1, T-AUD-673 D6 (twin D16)). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-673/D6 on cc2c8a13: `REPRO D6 idle_only=LEAN_MIXTURE with_persistent_high=VVT_FAILURE diagnose=CF-001/catalyst_failure(abstained=True)`.
2. `resolution.py` defines `_resolve_lean_timing_cosurvival(` and calls it once.
3. Baselines on cc2c8a13: gaslab `345 passed, 1 skipped, 4 deselected`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- One row for D6 and D16 (one cause, as triage S1 says).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `345 passed, 1 skipped, 4 deselected` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
resolution.py. After T-AUD-809. Precheck anchors on dispatch.

### Progress hook ###
T-AUD-808: persistent lean keeps LEAN_MIXTURE; D6 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
