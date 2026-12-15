# T-AUD-825 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-825 (triage S2, T-AUD-671 D12). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-671/D12 on cc2c8a13: `REPRO D12 aliased=True, modern_mask_empty=True, aggregator_modern_lambda_tol=0.02`.
2. `from_vehicle_dna(` is called only in `labs/comlab/tests/unit/test_horizon_context_injector.py`.
3. Baselines on cc2c8a13: comlab `1150 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- Fix, not remove: the probe is the pass line and the tests cover the method. Lost: removal (less code, but drops 6 tests and needs a new pass line).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `1150 passed, 5 skipped` |
| step 3 | DEFERRED | clean for this row's files |

### Exclusivity ###
horizon_context_injector.py only. Parallel-safe.

### Progress hook ###
T-AUD-825: injector returns a copy, modern mask agrees; D12 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-15): hand-back B65; R3 re-pins two injector tests (MODERN mask, copy not identity); step 2 base = count at First action. `corrections/T-AUD-825_correction_1.md`.
