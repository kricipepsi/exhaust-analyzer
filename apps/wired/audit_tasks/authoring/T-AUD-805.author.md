# T-AUD-805 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-805 (triage S1, T-AUD-673 D3). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-673/D3 on cc2c8a13: `REPRO D3 chem=LEAN_MIXTURE spec(LEAN_MIXTURE=5334.05<LEAN_MISFIRE=5431.55) abstained=True`.
2. `rule_engine.py` `def _specificity` sums `sig[g]["max"] - sig[g]["min"]` over `_GAS_KEYS`.
3. Baselines on cc2c8a13: gaslab `345 passed, 1 skipped, 4 deselected`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- Envelope from the whole ontology. Lost: the VVT_FAILURE box by name (couples code to one entry, and T-AUD-803 gates that entry).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `345 passed, 1 skipped, 4 deselected` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
rule_engine.py and GASLab tests. After T-AUD-803 (same suite). Parallel-safe with the resolution.py chain only if no R3 re-pin touches a test that chain edits.

### Progress hook ###
T-AUD-805: specificity normalised per gas envelope; D3 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
