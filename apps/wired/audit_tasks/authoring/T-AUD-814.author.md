# T-AUD-814 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-814 (triage S2, T-AUD-775 D2). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-775/D2 on cc2c8a13: `REPRO D2 no DTC, TIMING_RETARDED gas -> EF-004(ecu_fault) 0.9`.
2. EF-004 `dtc_evidence` = one row `["P0606"]`, `any_match`, `DEFINITIVE`.
3. Baselines on cc2c8a13: registry `728 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- GATING per the rule's description. Lost: remove the chemistry row (that is T-AUD-904's question).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `728 passed, 5 skipped` |
| step 3 | DEFERRED | restore only |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
ecu_fault.json only. Parallel-safe with all other rows here.

### Progress hook ###
T-AUD-814: EF-004 P0606 GATING; D2 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-14): hand-back B64; R3 re-pins four D2-artefact tests (registry 2, wired 2); step 3b added. `corrections/T-AUD-814_correction_1.md`.
